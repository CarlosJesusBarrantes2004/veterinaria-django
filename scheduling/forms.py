from django import forms
from .models import Appointment


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = [
            "client",
            "pet",
            "veterinarian",
            "start_time",
            "end_time",
            "reason",
            "status",
        ]

        widgets = {
            "client": forms.Select(attrs={"class": "form-control select2-enabled"}),
            "pet": forms.Select(attrs={"class": "form-control select2-enabled"}),
            "veterinarian": forms.Select(
                attrs={"class": "form-control select2-enabled"}
            ),
            "reason": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Reason/Service requested",
                }
            ),
            "status": forms.Select(attrs={"class": "form-control"}),
            "start_time": forms.DateTimeInput(
                attrs={"class": "form-control", "type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
            "end_time": forms.DateTimeInput(
                attrs={"class": "form-control", "type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
        }

    def clean(self):
        cleanned_data = super().clean()
        start_time = cleanned_data.get("start_time")
        end_time = cleanned_data.get("end_time")

        if start_time and end_time and start_time >= end_time:
            raise forms.ValidationError(
                "La hora de finalización debe ser posterior a la hora de inicio de la cita."
            )

        return cleanned_data
