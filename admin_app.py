import tkinter as tk
from tkinter import messagebox, ttk
import requests

API_URL = "http://127.0.0.1:8000/api"


class LabAdminApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Lab Technician Admin Dashboard")
        self.root.geometry("780x460")
        self.session = requests.Session()
        self.build_login_ui()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # --- SCREEN 1: STAFF LOGIN ---
    def build_login_ui(self):
        self.clear_screen()
        frame = ttk.Frame(self.root, padding=30)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        ttk.Label(frame, text="Staff Admin Login", font=("Segoe UI", 15, "bold")).grid(
            row=0, column=0, columnspan=2, pady=(0, 15)
        )

        ttk.Label(frame, text="Username:").grid(row=1, column=0, sticky="w", pady=5)
        self.user_entry = ttk.Entry(frame, width=28)
        self.user_entry.grid(row=1, column=1, pady=5, padx=10)

        ttk.Label(frame, text="Password:").grid(row=2, column=0, sticky="w", pady=5)
        self.pass_entry = ttk.Entry(frame, width=28, show="*")
        self.pass_entry.grid(row=2, column=1, pady=5, padx=10)

        ttk.Button(frame, text="Login", command=self.login).grid(
            row=3, column=0, columnspan=2, pady=15, sticky="ew"
        )

    def login(self):
        username = self.user_entry.get().strip()
        password = self.pass_entry.get().strip()

        try:
            res = self.session.post(
                f"{API_URL}/login/",
                json={"username": username, "password": password},
                timeout=5,
            )
            data = res.json()
            if res.status_code == 200 and data.get("status") == "ok":
                self.session.headers.update({"X-Staff-User": username})
                self.build_dashboard_ui()
            else:
                messagebox.showerror("Login Failed", data.get("error", "Login failed."))
        except requests.exceptions.ConnectionError:
            messagebox.showerror("Error", "Django server is not running on 127.0.0.1:8000.")
        except Exception as e:
            messagebox.showerror("Error", f"Unexpected error: {e}")

    # --- SCREEN 2: RESERVATIONS DASHBOARD ---
    def build_dashboard_ui(self):
        self.clear_screen()

        top = ttk.Frame(self.root, padding=10)
        top.pack(fill="x")
        ttk.Label(top, text="Computer Lab Reservations", font=("Segoe UI", 13, "bold")).pack(side="left")
        ttk.Button(top, text="Logout", command=self.build_login_ui).pack(side="right")

        # Table
        cols = ("id", "student", "item", "time_slot", "status")
        self.tree = ttk.Treeview(self.root, columns=cols, show="headings")
        for col, title, width in [
            ("id", "ID", 50),
            ("student", "Student", 150),
            ("item", "PC / Equipment", 180),
            ("time_slot", "Time Slot", 170),
            ("status", "Status", 120),
        ]:
            self.tree.heading(col, text=title)
            self.tree.column(col, width=width, anchor="center" if col in ("id", "status") else "w")
        self.tree.pack(fill="both", expand=True, padx=15, pady=5)

        # Action Buttons
        btn_bar = ttk.Frame(self.root, padding=10)
        btn_bar.pack(fill="x")

        ttk.Button(btn_bar, text="↻ Refresh", command=self.load_data).pack(side="left", padx=5)
        ttk.Button(btn_bar, text="✔ Approve", command=lambda: self.update_status("approve")).pack(side="left", padx=5)
        ttk.Button(btn_bar, text="↩ Mark Returned", command=lambda: self.update_status("return")).pack(side="left", padx=5)
        ttk.Button(btn_bar, text="⚠ Flag Damaged", command=lambda: self.update_status("flag_damaged")).pack(side="left", padx=5)

        self.load_data()

    def load_data(self):
        try:
            res = self.session.get(f"{API_URL}/reservations/", timeout=5)
            for row in self.tree.get_children():
                self.tree.delete(row)
            for r in res.json():
                self.tree.insert(
                    "", "end",
                    values=(r["id"], r["student_username"], r["item_name"], r["time_slot"], r["status"]),
                )
        except Exception as e:
            messagebox.showerror("Error", f"Could not fetch data: {e}")

    def update_status(self, action):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Select Row", "Please click a reservation row first.")
            return

        res_id = self.tree.item(selected[0], "values")[0]
        try:
            res = self.session.post(
                f"{API_URL}/reservations/{res_id}/update/",
                json={"action": action},
                timeout=5,
            )
            if res.status_code == 200:
                self.load_data()
            else:
                messagebox.showerror("Error", "Action failed.")
        except Exception as e:
            messagebox.showerror("Error", f"Connection failed: {e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = LabAdminApp(root)
    root.mainloop()