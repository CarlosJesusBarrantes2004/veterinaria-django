from django import forms
from .models import Species


class SpeciesCreateForm(forms.ModelForm):
    class Meta:
        model = Species
        fields = ["name", "code"]

        widgets = {
            "name": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Canino"}
            ),
            "code": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "CAN"}
            ),
        }


class SpeciesUpdateForm(forms.ModelForm):
    class Meta:
        model = Species
        fields = ["name", "code", "is_active"]

        widgets = {
            "name": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Canino"}
            ),
            "code": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "CAN"}
            ),
        }
