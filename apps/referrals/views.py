from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Referral


@login_required
def index(request):
    """Initial Referrals module landing page."""
    referrals = Referral.objects.select_related("patient")[:10]
    context = {
        "page_title": "Referrals",
        "total_referrals": Referral.objects.count(),
        "pending_referrals": Referral.objects.filter(
            status=Referral.Status.PENDING
        ).count(),
        "accepted_referrals": Referral.objects.filter(
            status=Referral.Status.ACCEPTED
        ).count(),
        "referrals": referrals,
    }
    return render(request, "referrals/index.html", context)
