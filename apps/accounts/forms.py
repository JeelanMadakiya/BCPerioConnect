import re

from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import (
    AuthenticationForm,
    PasswordChangeForm,
    UserCreationForm,
)

from .models import UserProfile

User = get_user_model()

PHONE_PATTERN = re.compile(r"^[+\d][\d\s\-()]{6,19}$")


class ClinicLoginForm(AuthenticationForm):
    """Bootstrap-styled login form extending Django's AuthenticationForm."""

    username = forms.CharField(
        max_length=150,
        label="Username",
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter your username",
                "autocomplete": "username",
                "autofocus": True,
            }
        ),
    )
    password = forms.CharField(
        label="Password",
        strip=False,
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter your password",
                "autocomplete": "current-password",
            }
        ),
    )

    error_messages = {
        "invalid_login": (
            "Invalid username or password. Please check your credentials and try again."
        ),
        "inactive": "This account is inactive. Contact your clinic administrator.",
    }


class UserRegistrationForm(UserCreationForm):
    """Registration form creating a non-privileged User and configuring their UserProfile."""

    first_name = forms.CharField(
        max_length=80,
        required=True,
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "First name"}
        ),
    )
    last_name = forms.CharField(
        max_length=80,
        required=True,
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "Last name"}
        ),
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
            attrs={"class": "form-control", "placeholder": "name@clinic.in"}
        ),
    )
    role = forms.ChoiceField(
        choices=[
            choice
            for choice in UserProfile.Role.choices
            if choice[0] != UserProfile.Role.ADMIN
        ],
        initial=UserProfile.Role.STAFF,
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    department = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "e.g., Periodontics"}
        ),
    )
    phone = forms.CharField(
        max_length=20,
        required=False,
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "+91 98765 43210"}
        ),
    )

    class Meta:
        model = User
        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
            "password1",
            "password2",
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].widget.attrs.update(
            {
                "class": "form-control",
                "placeholder": "Choose a username",
                "autocomplete": "username",
            }
        )
        self.fields["password1"].widget.attrs.update(
            {
                "class": "form-control",
                "placeholder": "Create a strong password",
                "autocomplete": "new-password",
            }
        )
        self.fields["password2"].widget.attrs.update(
            {
                "class": "form-control",
                "placeholder": "Confirm your password",
                "autocomplete": "new-password",
            }
        )

    def clean_email(self) -> str:
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "An account with this email address already exists."
            )
        return email

    def clean_phone(self) -> str:
        phone = self.cleaned_data.get("phone", "").strip()
        digits = re.sub(r"\D", "", phone)
        if phone and (not PHONE_PATTERN.match(phone) or not (7 <= len(digits) <= 15)):
            raise forms.ValidationError(
                "Enter a valid phone number containing 7 to 15 digits."
            )
        return phone

    def save(self, commit: bool = True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data["first_name"].strip()
        user.last_name = self.cleaned_data["last_name"].strip()
        user.email = self.cleaned_data["email"]
        # Explicitly prevent privilege escalation through public registration.
        user.is_staff = False
        user.is_superuser = False
        if commit:
            user.save()
            profile, _ = UserProfile.objects.get_or_create(user=user)
            selected_role = self.cleaned_data["role"]
            if selected_role == UserProfile.Role.ADMIN:
                selected_role = UserProfile.Role.STAFF
            profile.role = selected_role
            profile.department = self.cleaned_data.get("department", "").strip()
            profile.phone = self.cleaned_data.get("phone", "").strip()
            profile.is_verified = False
            profile.save()
        return user


class UserAccountUpdateForm(forms.ModelForm):
    """Allow an authenticated user to update their basic account details."""

    first_name = forms.CharField(
        max_length=80,
        required=True,
        widget=forms.TextInput(attrs={"class": "form-control"}),
    )
    last_name = forms.CharField(
        max_length=80,
        required=True,
        widget=forms.TextInput(attrs={"class": "form-control"}),
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={"class": "form-control"}),
    )

    class Meta:
        model = User
        fields = ("first_name", "last_name", "email")

    def clean_email(self) -> str:
        email = self.cleaned_data["email"].strip().lower()
        qs = User.objects.filter(email__iexact=email).exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError(
                "Another account is already using this email address."
            )
        return email


class UserProfileUpdateForm(forms.ModelForm):
    """Allow an authenticated user to update their clinic profile contact details."""

    class Meta:
        model = UserProfile
        fields = ("department", "phone")
        widgets = {
            "department": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "e.g., Periodontics"}
            ),
            "phone": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "+91 98765 43210"}
            ),
        }

    def clean_phone(self) -> str:
        phone = self.cleaned_data.get("phone", "").strip()
        digits = re.sub(r"\D", "", phone)
        if phone and (not PHONE_PATTERN.match(phone) or not (7 <= len(digits) <= 15)):
            raise forms.ValidationError(
                "Enter a valid phone number containing 7 to 15 digits."
            )
        return phone


class ClinicPasswordChangeForm(PasswordChangeForm):
    """Bootstrap-styled password change form for authenticated users."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({"class": "form-control"})
