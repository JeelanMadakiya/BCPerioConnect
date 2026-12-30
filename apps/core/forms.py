import re

from django import forms

PHONE_PATTERN = re.compile(r"^[+\d][\d\s\-()]{6,19}$")


class ContactInquiryForm(forms.Form):
    """Public clinic contact inquiry form with strict validation and bot honeypot."""

    # Invisible honeypot field left blank by human visitors.
    website = forms.CharField(
        required=False,
        label="Website",
        widget=forms.TextInput(
            attrs={
                "class": "honeypot-field",
                "tabindex": "-1",
                "autocomplete": "off",
                "aria-hidden": "true",
            }
        ),
    )

    name = forms.CharField(
        label="Full Name",
        min_length=2,
        max_length=100,
        required=True,
        error_messages={
            "required": "Please enter your full name.",
            "min_length": "Name must be at least 2 characters long.",
            "max_length": "Name cannot exceed 100 characters.",
        },
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter your full name",
                "autocomplete": "name",
            }
        ),
    )
    email = forms.EmailField(
        label="Email Address",
        max_length=150,
        required=True,
        error_messages={
            "required": "Please enter your email address.",
            "invalid": "Please enter a valid email address.",
            "max_length": "Email address cannot exceed 150 characters.",
        },
        widget=forms.EmailInput(
            attrs={
                "class": "form-control",
                "placeholder": "you@example.com",
                "autocomplete": "email",
            }
        ),
    )
    phone = forms.CharField(
        label="Phone Number",
        max_length=20,
        required=True,
        error_messages={
            "required": "Please enter your contact phone number.",
            "max_length": "Phone number cannot exceed 20 characters.",
        },
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "+91 98765 43210",
                "autocomplete": "tel",
            }
        ),
    )
    subject = forms.CharField(
        label="Subject",
        min_length=3,
        max_length=150,
        required=True,
        error_messages={
            "required": "Please enter a subject for your inquiry.",
            "min_length": "Subject must be at least 3 characters long.",
            "max_length": "Subject cannot exceed 150 characters.",
        },
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "e.g., General Inquiry or Consultation Question",
            }
        ),
    )
    message = forms.CharField(
        label="Message",
        min_length=10,
        max_length=2000,
        required=True,
        error_messages={
            "required": "Please enter your message.",
            "min_length": "Please provide a brief message (at least 10 characters).",
            "max_length": "Message cannot exceed 2,000 characters.",
        },
        widget=forms.Textarea(
            attrs={
                "class": "form-control",
                "rows": 5,
                "placeholder": (
                    "Write your general inquiry here. Please do not include sensitive "
                    "medical history or personal health records in this form."
                ),
            }
        ),
    )

    def clean_website(self) -> str:
        value = self.cleaned_data.get("website", "").strip()
        if value:
            raise forms.ValidationError("Invalid form submission.")
        return value

    def clean_name(self) -> str:
        name = self.cleaned_data["name"].strip()
        if len(name) < 2:
            raise forms.ValidationError("Name must be at least 2 characters long.")
        return name

    def clean_email(self) -> str:
        return self.cleaned_data["email"].strip().lower()

    def clean_phone(self) -> str:
        phone = self.cleaned_data["phone"].strip()
        digits = re.sub(r"\D", "", phone)
        if not PHONE_PATTERN.match(phone) or not (7 <= len(digits) <= 15):
            raise forms.ValidationError(
                "Enter a valid phone number containing 7 to 15 digits."
            )
        return phone

    def clean_subject(self) -> str:
        subject = self.cleaned_data["subject"].strip()
        if len(subject) < 3:
            raise forms.ValidationError("Subject must be at least 3 characters long.")
        return subject

    def clean_message(self) -> str:
        message = self.cleaned_data["message"].strip()
        if len(message) < 10:
            raise forms.ValidationError(
                "Please provide a brief message (at least 10 characters)."
            )
        return message
