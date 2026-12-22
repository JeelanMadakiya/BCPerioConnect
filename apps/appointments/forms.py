from django import forms

from .models import Appointment


class AppointmentForm(forms.ModelForm):
    """Foundational ModelForm for clinic appointments."""

    class Meta:
        model = Appointment
        fields = (
            "patient",
            "staff_member",
            "treatment",
            "scheduled_at",
            "status",
            "notes",
        )
        widgets = {
            "patient": forms.Select(attrs={"class": "form-select"}),
            "staff_member": forms.Select(attrs={"class": "form-select"}),
            "treatment": forms.Select(attrs={"class": "form-select"}),
            "scheduled_at": forms.DateTimeInput(
                attrs={"class": "form-control", "type": "datetime-local"}
            ),
            "status": forms.Select(attrs={"class": "form-select"}),
            "notes": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }
