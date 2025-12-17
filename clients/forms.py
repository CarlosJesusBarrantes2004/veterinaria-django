from django import forms
from .models import Client
from django.core.exceptions import ValidationError


class BaseClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = [
            "identification_number",
            "name",
            "last_name",
            "phone",
            "email",
            "address",
            "is_active",
        ]

        widgets = {
            "identification_number": forms.TextInput(attrs={"class": "form-control"}),
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "last_name": forms.TextInput(attrs={"class": "form-control"}),
            "phone": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Ej: 9XX XXX XXX"}
            ),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "address": forms.TextInput(
                attrs={
                    "class": "form-control",
                }
            ),
        }

    def clean_identification_number(self):
        dni = self.cleaned_data.get("identification_number")

        if len(dni) != 8 or not dni.isdigit():
            raise ValidationError(
                "El número de identificación debe ser un DNI válido de 8 dígitos numéricos"
            )

        return dni

    def clean_phone(self):
        phone = self.cleaned_data.get("phone")

        if len(phone) != 9:
            raise ValidationError(
                "El número de teléfono debe contener exactamente 9 dígitos"
            )

        if not phone.isdigit():
            raise ValidationError(
                "El número de teléfono solo debe contener caracteres numéricos."
            )

        if not phone.startswith("9"):
            raise ValidationError(
                "El número de teléfono debe empezar obligatoriamente con el dígito 9."
            )

        return phone


class ClientCreateForm(BaseClientForm):
    class Meta(BaseClientForm.Meta):
        fields = [f for f in BaseClientForm.Meta.fields if f != "is_active"]


class ClientUpdateForm(BaseClientForm):
    pass
