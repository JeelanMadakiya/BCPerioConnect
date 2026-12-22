from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Appointment


@login_required
def index(request):
    """Initial Appointments module landing page."""
    appointments = Appointment.objects.select_related(
        "patient", "staff_member", "treatment"
    )[:10]
    context = {
        "page_title": "Appointments",
        "total_appointments": Appointment.objects.count(),
        "scheduled_appointments": Appointment.objects.filter(
            status=Appointment.Status.SCHEDULED
        ).count(),
        "confirmed_appointments": Appointment.objects.filter(
            status=Appointment.Status.CONFIRMED
        ).count(),
        "appointments": appointments,
    }
    return render(request, "appointments/index.html", context)
