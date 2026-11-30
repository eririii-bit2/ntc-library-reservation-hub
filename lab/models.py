from django.contrib.auth.models import User
from django.db import models


class LabItem(models.Model):
    CATEGORY_CHOICES = [
        ('PC', 'PC Station'),
        ('Equipment', 'Lab Equipment'),
    ]
    STATUS_CHOICES = [
        ('Available', 'Available'),
        ('Reserved', 'Reserved'),
        ('Damaged', 'Damaged'),
    ]

    name = models.CharField(max_length=100)  # e.g., PC-01  , Arduino Uno Kit
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='PC')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Available')

    def __str__(self):
        return f"{self.name} ({self.category}) - {self.status}"


class Reservation(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Active', 'Active'),
        ('Returned', 'Returned'),
        ('Flagged Damaged', 'Flagged Damaged'),
    ]

    student = models.ForeignKey(User, on_delete=models.CASCADE)
    item = models.ForeignKey(LabItem, on_delete=models.CASCADE)
    time_slot = models.CharField(max_length=100)  # e.g., "10:00 AM - 12:00 PM"
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"#{self.id} - {self.student.username} -> {self.item.name}"