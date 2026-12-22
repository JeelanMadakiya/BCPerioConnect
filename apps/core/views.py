from django.contrib.auth import get_user_model
from django.shortcuts import render

from apps.appointments.models import Appointment
from apps.patients.models import Patient
from apps.referrals.models import Referral
from apps.staff.models import StaffMember
from apps.treatments.models import Treatment

User = get_user_model()


def dashboard(request):
    """Render the BCPerioConnect main dashboard."""
    module_counts = None
    if request.user.is_authenticated:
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
