from django.contrib import admin
from .models import LabItem, Reservation

admin.site.register(LabItem)
admin.site.register(Reservation)