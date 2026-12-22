from django import forms

from .models import Referral


class ReferralForm(forms.ModelForm):
    """Foundational ModelForm for patient referrals."""

    class Meta:
        model = Referral
        fields = (
            "patient",
            "referring_doctor",
            "referring_clinic",
            "reason",
            "status",
            "referral_date",
        )
        widgets = {
            "patient": forms.Select(attrs={"class": "form-select"}),
            "referring_doctor": forms.TextInput(attrs={"class": "form-control"}),
            "referring_clinic": forms.TextInput(attrs={"class": "form-control"}),
            "reason": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "status": forms.Select(attrs={"class": "form-select"}),
            "referral_date": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
        }
