from datetime import datetime
import requests
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from .forms import ReservationForm
from .models import LabItem, Reservation


def get_manila_time():
    """External API integration using WorldTimeAPI with safe offline fallback."""
    try:
        res = requests.get("http://worldtimeapi.org/api/timezone/Asia/Manila", timeout=3)
        if res.status_code == 200:
            raw_dt = res.json().get("datetime", "")
            return raw_dt[:19].replace("T", " ") + " (WorldTimeAPI)"
    except Exception:
        pass
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " (Local Server)"


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'lab/register.html', {'form': form})


@login_required
def dashboard_view(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save(commit=False)
            reservation.student = request.user
            reservation.save()

            # Mark item as Reserved so others cannot book it
            item = reservation.item
            item.status = 'Reserved'
            item.save()
            return redirect('dashboard')
    else:
        form = ReservationForm()

    context = {
        'form': form,
        'items': LabItem.objects.all(),
        'my_reservations': Reservation.objects.filter(student=request.user).order_by('-created_at'),
        'current_time': get_manila_time(),
    }
    return render(request, 'lab/dashboard.html', context)
