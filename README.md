# NTC Library Reservation Hub

### Project Overview
This system lets students Laboratory equipment in NTC Library locally through a Django web portal without waiting in line.

### Tools
1. Visual Studio Code
2. Django
3. Python
4. WorldTimeAPI
5. SQLite
6. HTML, CSS, Tkinter

### Setup
1. **Clone** the repository and navigate into the project directory:
```bash
git clone (https://github.com/eririii-bit2/ntc-library-reservation-hub.git)
cd ntc-library-reservation-hub

```
2. **Create and activate** a virtual environment:
```bash
python -m venv venv
  # Windows PowerShell:
venv/Scripts/activate
  # macOS / Linux:
source venv/bin/activate

```
3. **Install** `django`:
```bash
python -m pip install django
 
```
4. **Create** admin
```bash
python manage.py createsuperuser
```
and follow the instructions.

6. **Run** the server:
```bash
python manage.py runserver

```
----
### Folder Structure
```text
ntc-library-reservation-hub/
├── manage.py
├── db..sqlite3
├── admin_app.py
├── core/
│   ├── settings.py
│   └── urls.py
└── lab/
    ├── admin.py
    ├── api_views.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── urls.py
    ├── views.py
    ├── static/
    │   └── lab/
    │       ├── css/
    │       │   └── style.css
    │       └── images/
    │           └── logo.jpg
    └── templates/
        └── lab/
            ├── base.html
            ├── dashboard.html
            ├── register.html
            └── registration/
                └── login.html

```
