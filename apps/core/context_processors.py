"""Shared template context processors for BCPerioConnect."""

import platform

import django
from django.conf import settings
from django.utils import timezone

from .clinic_config import APPROVED_IMAGES, PUBLIC_NAV_ITEMS, get_clinic_profile

MODULE_NAVIGATION = [
    {
        "key": "core",
        "name": "Dashboard",
        "url_name": "core:dashboard",
        "path_prefix": "/dashboard/",
        "icon": "bi-grid-1x2",
        "short_description": "Clinic overview, quick actions, and live module totals.",
        "protected": True,
        "phase_note": "Workspace overview",
    },
    {
        "key": "patients",
        "name": "Patients",
        "url_name": "patients:index",
        "path_prefix": "/patients/",
        "icon": "bi-people",
        "short_description": "Patient directory, identifiers, and contact records.",
        "protected": True,
        "phase_note": "Patient registry",
    },
    {
        "key": "appointments",
        "name": "Appointments",
        "url_name": "appointments:index",
        "path_prefix": "/appointments/",
        "icon": "bi-calendar2-check",
        "short_description": "Patient consultations, clinician assignments, and visit statuses.",
        "protected": True,
        "phase_note": "Visit scheduling",
    },
    {
        "key": "treatments",
        "name": "Treatments",
        "url_name": "treatments:index",
        "path_prefix": "/treatments/",
        "icon": "bi-clipboard2-pulse",
        "short_description": "Periodontal procedure catalog and standard chair durations.",
        "protected": True,
        "phase_note": "Procedure catalog",
    },
    {
        "key": "referrals",
        "name": "Referrals",
        "url_name": "referrals:index",
        "path_prefix": "/referrals/",
        "icon": "bi-arrow-left-right",
        "short_description": "Incoming dentist referrals and review status tracking.",
        "protected": True,
        "phase_note": "Referral intake",
    },
    {
        "key": "staff",
        "name": "Staff",
        "url_name": "staff:index",
        "path_prefix": "/staff/",
        "icon": "bi-person-badge",
        "short_description": "Periodontists, hygienists, dental assistants, and clinic staff.",
        "protected": True,
        "phase_note": "Clinical team",
    },
    {
        "key": "accounts",
        "name": "Accounts",
        "url_name": "accounts:profile",
        "path_prefix": "/accounts/",
        "icon": "bi-shield-lock",
        "short_description": "Profile settings, password security, and session management.",
        "protected": True,
        "phase_note": "Account & security",
    },
]


def clinic_context(request):
    """Inject application branding, public clinic profile, and navigation state."""
    current_namespace = ""
    current_url_name = ""
    if getattr(request, "resolver_match", None):
        current_namespace = request.resolver_match.namespace or ""
        current_url_name = request.resolver_match.url_name or ""

    clinic_profile = get_clinic_profile()

    return {
        "CLINIC_APP_NAME": clinic_profile["name"],
        "CLINIC_TAGLINE": clinic_profile["tagline"],
        "CLINIC_VERSION": getattr(settings, "CLINIC_VERSION", "1.0"),
        "CLINIC_PROFILE": clinic_profile,
        "APPROVED_IMAGES": APPROVED_IMAGES,
        "PUBLIC_NAV_ITEMS": PUBLIC_NAV_ITEMS,
        "MODULE_NAVIGATION": MODULE_NAVIGATION,
        "ACTIVE_MODULE": current_namespace,
        "ACTIVE_PUBLIC_PAGE": current_url_name,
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
