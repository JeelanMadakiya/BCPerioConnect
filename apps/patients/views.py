from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Patient


@login_required
def index(request):
    """Initial Patients module landing page."""
    patients = Patient.objects.all()[:10]
    context = {
        "page_title": "Patients",
        "total_patients": Patient.objects.count(),
        "active_patients": Patient.objects.filter(is_active=True).count(),
        "patients": patients,
    }
    return render(request, "patients/index.html", context)
