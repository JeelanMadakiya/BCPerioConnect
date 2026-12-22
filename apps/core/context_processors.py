"""Shared template context processors for BCPerioConnect."""

import platform

import django
from django.conf import settings
from django.utils import timezone


MODULE_NAVIGATION = [
    {
        "key": "core",
        "name": "Dashboard",
        "url_name": "core:dashboard",
        "path_prefix": "/",
        "icon": "bi-grid-1x2",
        "short_description": "Clinic overview, quick actions, and system status.",
        "protected": False,
        "phase_note": "Active workspace overview",
    },
    {
        "key": "patients",
        "name": "Patients",
        "url_name": "patients:index",
        "path_prefix": "/patients/",
        "icon": "bi-people",
        "short_description": "Patient registry and foundational clinical record structure.",
        "protected": True,
        "phase_note": "Patient model & registry foundation",
    },
    {
        "key": "appointments",
        "name": "Appointments",
        "url_name": "appointments:index",
        "path_prefix": "/appointments/",
        "icon": "bi-calendar2-check",
        "short_description": "Clinic scheduling foundation linked to patients, staff, and treatments.",
        "protected": True,
        "phase_note": "Scheduling model & view foundation",
    },
    {
        "key": "treatments",
        "name": "Treatments",
        "url_name": "treatments:index",
        "path_prefix": "/treatments/",
        "icon": "bi-clipboard2-pulse",
        "short_description": "Periodontal procedure catalog and treatment record foundation.",
        "protected": True,
        "phase_note": "Treatment catalog foundation",
    },
    {
        "key": "referrals",
        "name": "Referrals",
        "url_name": "referrals:index",
        "path_prefix": "/referrals/",
        "icon": "bi-arrow-left-right",
        "short_description": "Incoming and outgoing specialist referral tracking foundation.",
        "protected": True,
        "phase_note": "Referral tracking foundation",
    },
    {
        "key": "staff",
        "name": "Staff",
        "url_name": "staff:index",
        "path_prefix": "/staff/",
        "icon": "bi-person-badge",
        "short_description": "Periodontists, hygienists, assistants, and clinic staff directory.",
        "protected": True,
        "phase_note": "Staff directory foundation",
    },
    {
        "key": "accounts",
        "name": "Accounts",
        "url_name": "accounts:profile",
        "path_prefix": "/accounts/",
        "icon": "bi-shield-lock",
        "short_description": "Authentication, user registration, profile management, and access control.",
        "protected": True,
        "phase_note": "Auth & profile foundation",
    },
]


def clinic_context(request):
    """Inject application branding, navigation metadata, and active route state."""
    current_namespace = ""
    if getattr(request, "resolver_match", None):
        current_namespace = request.resolver_match.namespace or ""

    return {
        "CLINIC_APP_NAME": getattr(settings, "CLINIC_APP_NAME", "BCPerioConnect"),
        "CLINIC_TAGLINE": getattr(
            settings, "CLINIC_TAGLINE", "Clinic Management System"
        ),
        "CLINIC_VERSION": getattr(settings, "CLINIC_VERSION", "0.1.0"),
        "MODULE_NAVIGATION": MODULE_NAVIGATION,
        "ACTIVE_MODULE": current_namespace,
        "SYSTEM_INFO": {
            "django_version": django.get_version(),
            "python_version": platform.python_version(),
            "database_engine": "SQLite",
            "timezone": settings.TIME_ZONE,
            "language": settings.LANGUAGE_CODE,
            "local_time": timezone.localtime(timezone.now()),
            "debug_mode": settings.DEBUG,
        },
    }
