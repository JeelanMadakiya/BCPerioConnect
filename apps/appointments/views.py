from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Appointment


def request_appointment(request):
    """
    Public appointment request integration foundation.

    Connects public Request an Appointment actions to the existing appointments
    and accounts modules without bypassing authentication or claiming an
    appointment has been booked online.
    """
    context = {
        "page_title": "Request an Appointment",
    }
    return render(request, "appointments/request.html", context)


@login_required
def index(request):
    """Protected Appointments management landing page."""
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
