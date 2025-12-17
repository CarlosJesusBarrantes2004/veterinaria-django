from django import forms
from .models import Pet
from clients.models import Client
from catalogs.models import Species


class BasePetForm(forms.ModelForm):
    primary_owner = forms.ModelChoiceField(
        queryset=Client.objects.filter(is_active=True).order_by("last_name"),
        label="Dueño Principal (Obligatorio)",
        widget=forms.Select(attrs={"class": "form-control select2-enabled"}),
    )

    emergency_contact = forms.ModelChoiceField(
        queryset=Client.objects.filter(is_active=True).order_by("last_name"),
        label="Contacto de Emergencia (Opcional)",
        required=False,
        widget=forms.Select(attrs={"class": "form-control select2-enabled"}),
    )

    class Meta:
        model = Pet
        fields = [
            "name",
            "species",
            "breed",
            "date_of_birth",
            "gender",
            "color",
            "is_active",
        ]

        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "species": forms.Select(attrs={"class": "form-control select2-enabled"}),
            "breed": forms.TextInput(attrs={"class": "form-control"}),
            "date_of_birth": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "gender": forms.Select(attrs={"class": "form-control"}),
            "color": forms.TextInput(attrs={"class": "form-control"}),
        }

    def clean(self):
        cleanned_data = super().clean()
        owner = cleanned_data.get("primary_owner")
        emergency = cleanned_data.get("emergency_contact")

        if owner and emergency and owner == emergency:
            raise forms.ValidationError(
                "El Dueño Principal y el Contacto de Emergencia no pueden ser la misma persona"
            )

        return cleanned_data


class PetCreateForm(BasePetForm):
    class Meta(BasePetForm.Meta):
        fields = [f for f in BasePetForm.Meta.fields if f != "is_active"]


class PetUpdateForm(BasePetForm):
    pass
