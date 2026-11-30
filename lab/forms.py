from django import forms
from .models import LabItem, Reservation


class ReservationForm(forms.ModelForm):
    TIME_SLOTS = [
        ('08:00 AM - 10:00 AM', '08:00 AM - 10:00 AM'),
        ('10:00 AM - 12:00 PM', '10:00 AM - 12:00 PM'),
        ('01:00 PM - 03:00 PM', '01:00 PM - 03:00 PM'),
        ('03:00 PM - 05:00 PM', '03:00 PM - 05:00 PM'),
    ]
    time_slot = forms.ChoiceField(choices=TIME_SLOTS)

    class Meta:
        model = Reservation
        fields = ['item', 'time_slot']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Only show Available items in the student dropdown
        self.fields['item'].queryset = LabItem.objects.filter(status='Available')