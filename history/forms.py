from django import forms
from .models import Consultation


class ConsultationForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        is_preloaded = kwargs.pop("is_preloaded", False)

        super().__init__(*args, **kwargs)

        if is_preloaded or self.instance.pk:
            fields_to_disable = ["appointment", "pet", "veterinarian"]

            for field_name in fields_to_disable:
                if field_name in self.fields:
                    self.fields[field_name].widget.attrs["readonly"] = "readonly"
                    self.fields[field_name].widget.attrs["class"] = (
                        self.fields[field_name].widget.attrs.get("class", "")
                        + "bg-light"
                    )

    class Meta:
        model = Consultation
        fields = [
            "appointment",
            "pet",
            "veterinarian",
            "reason",
            "event_type",
            "weight_kg",
            "temperature",
            "diagnosis",
            "treatment",
        ]

        widgets = {
            "appointment": forms.Select(attrs={"class": "form-control"}),
            "pet": forms.Select(attrs={"class": "form-control select2-enabled"}),
            "veterinarian": forms.Select(
                attrs={"class": "form-control select2-enabled"}
            ),
            "reason": forms.TextInput(attrs={"class": "form-control"}),
            "event_type": forms.Select(attrs={"class": "form-control"}),
            "weight_kg": forms.NumberInput(
                attrs={"class": "form-control", "step": "0.01"}
            ),
            "temperature": forms.NumberInput(
                attrs={"class": "form-control", "step": "0.01"}
            ),
            "diagnosis": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "treatment": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
        }
