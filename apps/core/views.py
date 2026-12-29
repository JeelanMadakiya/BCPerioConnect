import logging

from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from apps.appointments.models import Appointment
from apps.patients.models import Patient
from apps.referrals.models import Referral
from apps.staff.models import StaffMember
from apps.treatments.models import Treatment

from .clinic_config import (
    ABOUT_CLINIC_CONTENT,
    DENTAL_IMPLANT_CONTENT,
    PATIENT_INFO_CONTENT,
    PERIODONTAL_SERVICES_CATALOG,
    TREATMENT_INFORMATION_CATEGORIES,
    WHY_CHOOSE_ITEMS,
)
from .forms import ContactInquiryForm

User = get_user_model()
logger = logging.getLogger(__name__)


def home(request):
    """Public clinic homepage."""
    active_treatments = Treatment.objects.filter(is_active=True)[:6]
    context = {
        "page_title": "Home",
        "why_choose_items": WHY_CHOOSE_ITEMS,
        "featured_services": PERIODONTAL_SERVICES_CATALOG[:3],
        "implant_highlights": DENTAL_IMPLANT_CONTENT["general_benefits"][:3],
        "treatment_categories": TREATMENT_INFORMATION_CATEGORIES[:4],
        "active_treatments": active_treatments,
        "patient_highlights": PATIENT_INFO_CONTENT["visit_preparation"][:3],
    }
    return render(request, "public/home.html", context)


def about(request):
    """Public About the Clinic page."""
    context = {
        "page_title": "About the Clinic",
        "about_content": ABOUT_CLINIC_CONTENT,
        "why_choose_items": WHY_CHOOSE_ITEMS,
    }
    return render(request, "public/about.html", context)


def periodontal_services(request):
    """Public Periodontal Services page."""
    periodontal_categories = [
        Treatment.Category.DIAGNOSTIC,
        Treatment.Category.PREVENTIVE,
        Treatment.Category.SURGICAL,
        Treatment.Category.MAINTENANCE,
    ]
    clinic_treatments = Treatment.objects.filter(
        is_active=True, category__in=periodontal_categories
    )
    context = {
        "page_title": "Periodontal Services",
        "services": PERIODONTAL_SERVICES_CATALOG,
        "clinic_treatments": clinic_treatments,
    }
    return render(request, "public/periodontal_services.html", context)


def dental_implants(request):
    """Public Dental Implants information page."""
    implant_treatments = Treatment.objects.filter(
        is_active=True, category=Treatment.Category.IMPLANTOLOGY
    )
    context = {
        "page_title": "Dental Implants",
        "implant_content": DENTAL_IMPLANT_CONTENT,
        "implant_treatments": implant_treatments,
    }
    return render(request, "public/dental_implants.html", context)


def treatment_information(request):
    """Public Treatment Information guide page."""
    active_treatments = Treatment.objects.filter(is_active=True)
    treatments_by_category = {}
    for treatment in active_treatments:
        treatments_by_category.setdefault(treatment.category, []).append(treatment)

    enriched_categories = []
    for item in TREATMENT_INFORMATION_CATEGORIES:
        enriched_categories.append(
            {
                **item,
                "clinic_treatments": treatments_by_category.get(
                    item["category_key"], []
                ),
            }
        )

    context = {
        "page_title": "Treatment Information",
        "categories": enriched_categories,
        "has_db_treatments": active_treatments.exists(),
    }
    return render(request, "public/treatment_information.html", context)


def contact(request):
    """Public Contact page with validated inquiry form and safe local handling."""
    initial_data = {}
    prefill_subject = request.GET.get("subject", "").strip()
    if prefill_subject:
        initial_data["subject"] = prefill_subject[:150]

    if request.method == "POST":
        form = ContactInquiryForm(request.POST)
        if form.is_valid():
            cleaned = form.cleaned_data
            # Local development safe handling: log inquiry without falsely claiming
            # that an external email has been delivered.
            logger.info(
                "BCPerioConnect local contact inquiry received | name=%s | email=%s | phone=%s | subject=%s",
                cleaned["name"],
                cleaned["email"],
                cleaned["phone"],
                cleaned["subject"],
            )
            messages.success(
                request,
                f"Thank you, {cleaned['name']}. Your inquiry has been recorded locally "
                "for development review. Outbound email delivery is not configured in "
                "this local environment.",
            )
            return redirect("core:contact")
        messages.error(
            request,
            "Please review and correct the highlighted fields before submitting your inquiry.",
        )
    else:
        form = ContactInquiryForm(initial=initial_data)

    context = {
        "page_title": "Contact",
        "form": form,
    }
    return render(request, "public/contact.html", context)


def patient_information(request):
    """Public Patient Information page."""
    context = {
        "page_title": "Patient Information",
        "patient_info": PATIENT_INFO_CONTENT,
    }
    return render(request, "public/patient_information.html", context)


@login_required
def dashboard(request):
    """Protected internal Clinic Management Dashboard (Week 1 foundation)."""
    module_counts = {
        "patients": Patient.objects.count(),
        "appointments": Appointment.objects.count(),
        "treatments": Treatment.objects.count(),
        "referrals": Referral.objects.count(),
        "staff": StaffMember.objects.count(),
        "accounts": User.objects.count(),
    }

    context = {
        "page_title": "Dashboard",
        "module_counts": module_counts,
    }
    return render(request, "core/dashboard.html", context)


def error_400(request, exception):
    return render(request, "errors/400.html", status=400)


def error_403(request, exception):
    return render(request, "errors/403.html", status=403)


def error_404(request, exception):
    return render(request, "errors/404.html", status=404)


def error_500(request):
    return render(request, "errors/500.html", status=500)
