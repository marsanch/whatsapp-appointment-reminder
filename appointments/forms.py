from django import forms
from .models import Appointment

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ["client_name", "client_phone", "appointment_date"]
        widgets = {
            "appointment_date": forms.DateTimeInput(attrs={"type": "datetime-local", "class": "form-control"}),
            "client_name": forms.TextInput(attrs={"class": "form-control"}),
            "client_phone": forms.TextInput(attrs={"class": "form-control"}),
        }

