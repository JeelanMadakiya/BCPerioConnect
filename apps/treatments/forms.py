from django import forms

from .models import Treatment


class TreatmentForm(forms.ModelForm):
    """Foundational ModelForm for periodontal treatments."""

    class Meta:
        model = Treatment
        fields = (
            "code",
            "name",
            "category",
            "description",
            "default_duration_minutes",
            "is_active",
        )
        widgets = {
            "code": forms.TextInput(attrs={"class": "form-control"}),
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "category": forms.Select(attrs={"class": "form-select"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "default_duration_minutes": forms.NumberInput(
                attrs={"class": "form-control", "min": 5, "max": 480}
            ),
            "is_active": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }
