import logging

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView, PasswordChangeView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy

from apps.core.security import (
    clear_rate_limit,
    get_client_ip,
    is_rate_limited,
    record_rate_limit_hit,
    sanitize_for_log,
)

from .forms import (
    ClinicLoginForm,
    ClinicPasswordChangeForm,
    UserAccountUpdateForm,
    UserProfileUpdateForm,
    UserRegistrationForm,
)
from .models import UserProfile

logger = logging.getLogger(__name__)


class ClinicLoginView(LoginView):
    """Clinic authentication login view with brute-force rate limiting."""

    template_name = "accounts/login.html"
    authentication_form = ClinicLoginForm
    redirect_authenticated_user = True

    def _rate_limit_id(self) -> str:
        ip = get_client_ip(self.request)
        username = (self.request.POST.get("username") or "").strip().lower()
        return f"{ip}:{username}"

    def post(self, request, *args, **kwargs):
        limit = getattr(settings, "AUTH_LOGIN_MAX_ATTEMPTS", 5)
        identifier = self._rate_limit_id()
        if is_rate_limited("login", identifier, limit):
            logger.warning(
                "Login rate limit triggered | ip=%s | username=%s",
                sanitize_for_log(get_client_ip(request), 64),
                sanitize_for_log(request.POST.get("username", ""), 80),
            )
            form = self.get_form()
            form.add_error(
                None,
                "Too many failed sign-in attempts. Please wait a few minutes and try again.",
            )
            return self.render_to_response(self.get_context_data(form=form), status=429)
        return super().post(request, *args, **kwargs)

    def form_valid(self, form):
        clear_rate_limit("login", self._rate_limit_id())
        user = form.get_user()
        display_name = user.get_full_name() or user.username
        messages.success(self.request, f"Welcome back, {display_name}.")
        return super().form_valid(form)

    def form_invalid(self, form):
        window = getattr(settings, "AUTH_LOGIN_WINDOW_SECONDS", 300)
        record_rate_limit_hit("login", self._rate_limit_id(), window)
        return super().form_invalid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_title"] = "Sign In"
        return context


class ClinicLogoutView(LogoutView):
    """POST-only logout view using Django's built-in LogoutView."""

    next_page = reverse_lazy("core:home")

    def dispatch(self, request, *args, **kwargs):
        if request.method == "POST" and request.user.is_authenticated:
            messages.info(request, "You have been signed out safely.")
        return super().dispatch(request, *args, **kwargs)


class ClinicPasswordChangeView(LoginRequiredMixin, PasswordChangeView):
    """Authenticated password update flow using Django's PasswordChangeView."""

    template_name = "accounts/password_change.html"
    form_class = ClinicPasswordChangeForm
    success_url = reverse_lazy("accounts:profile")

    def form_valid(self, form):
        messages.success(self.request, "Your password has been updated securely.")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_title"] = "Change Password"
        return context


def register_view(request):
    """Account registration view with per-IP rate limiting."""
    if request.user.is_authenticated:
        messages.info(request, "You are already signed in.")
        return redirect("core:dashboard")

    if request.method == "POST":
        client_ip = get_client_ip(request)
        limit = getattr(settings, "PUBLIC_FORM_MAX_SUBMISSIONS", 10)
        window = getattr(settings, "PUBLIC_FORM_WINDOW_SECONDS", 900)
        if is_rate_limited("register", client_ip, limit):
            form = UserRegistrationForm()
            form.add_error(
                None,
                "Too many registration requests from this connection. Please try again later.",
            )
            return render(
                request,
                "accounts/register.html",
                {"page_title": "Create Account", "form": form},
                status=429,
            )

        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            record_rate_limit_hit("register", client_ip, window)
            user = form.save()
            messages.success(
                request,
                f"Account created for {user.username}. Please sign in to continue.",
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
