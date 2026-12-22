from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy

from .forms import (
    ClinicLoginForm,
    UserAccountUpdateForm,
    UserProfileUpdateForm,
    UserRegistrationForm,
)
from .models import UserProfile


class ClinicLoginView(LoginView):
    """Clinic authentication login view."""

    template_name = "accounts/login.html"
    authentication_form = ClinicLoginForm
    redirect_authenticated_user = True

    def form_valid(self, form):
        user = form.get_user()
        display_name = user.get_full_name() or user.username
        messages.success(self.request, f"Welcome back, {display_name}.")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_title"] = "Sign In"
        return context


class ClinicLogoutView(LogoutView):
    """POST-only logout view using Django's built-in LogoutView."""

    next_page = reverse_lazy("core:dashboard")

    def dispatch(self, request, *args, **kwargs):
        if request.method == "POST" and request.user.is_authenticated:
            messages.info(request, "You have been signed out safely.")
        return super().dispatch(request, *args, **kwargs)


def register_view(request):
    """Foundation account registration view."""
    if request.user.is_authenticated:
        messages.info(request, "You are already signed in.")
        return redirect("core:dashboard")

    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(
                request,
                f"Account created for {user.username}. Please sign in to access clinic modules.",
            )
            return redirect("accounts:login")
        messages.error(
            request, "Please correct the highlighted errors below to create an account."
        )
    else:
        form = UserRegistrationForm()

    return render(
        request,
        "accounts/register.html",
        {
            "page_title": "Create Account",
            "form": form,
        },
    )


@login_required
def profile_view(request):
    """Authenticated user account and profile overview with update support."""
    profile, _ = UserProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        account_form = UserAccountUpdateForm(request.POST, instance=request.user)
        profile_form = UserProfileUpdateForm(request.POST, instance=profile)
        if account_form.is_valid() and profile_form.is_valid():
            account_form.save()
            profile_form.save()
            messages.success(request, "Your account details have been updated.")
            return redirect("accounts:profile")
        messages.error(
            request, "Could not update account details. Please review the form errors."
        )
    else:
        account_form = UserAccountUpdateForm(instance=request.user)
        profile_form = UserProfileUpdateForm(instance=profile)

    return render(
        request,
        "accounts/profile.html",
        {
            "page_title": "Account & Access",
            "profile": profile,
            "account_form": account_form,
            "profile_form": profile_form,
        },
    )
