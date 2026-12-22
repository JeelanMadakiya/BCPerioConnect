from django import forms

from .models import StaffMember


class StaffMemberForm(forms.ModelForm):
    """Foundational ModelForm for clinic staff records."""

    class Meta:
        model = StaffMember
        fields = (
            "employee_id",
            "first_name",
            "last_name",
            "role",
            "department",
            "phone",
            "email",
            "is_active",
        )
        widgets = {
            "employee_id": forms.TextInput(attrs={"class": "form-control"}),
            "first_name": forms.TextInput(attrs={"class": "form-control"}),
            "last_name": forms.TextInput(attrs={"class": "form-control"}),
            "role": forms.Select(attrs={"class": "form-select"}),
            "department": forms.TextInput(attrs={"class": "form-control"}),
            "phone": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "is_active": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }
