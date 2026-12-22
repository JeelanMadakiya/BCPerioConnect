from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import StaffMember


@login_required
def index(request):
    """Initial Staff module landing page."""
    staff_members = StaffMember.objects.select_related("user")[:10]
    context = {
        "page_title": "Staff",
        "total_staff": StaffMember.objects.count(),
        "active_staff": StaffMember.objects.filter(is_active=True).count(),
        "role_count": len(StaffMember.Role.choices),
        "staff_members": staff_members,
    }
    return render(request, "staff/index.html", context)
