from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Treatment


@login_required
def index(request):
    """Initial Treatments module landing page."""
    treatments = Treatment.objects.all()[:10]
    context = {
        "page_title": "Treatments",
        "total_treatments": Treatment.objects.count(),
        "active_treatments": Treatment.objects.filter(is_active=True).count(),
        "category_count": len(Treatment.Category.choices),
        "treatments": treatments,
    }
    return render(request, "treatments/index.html", context)
