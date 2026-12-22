from django.contrib import admin

from .models import Referral


@admin.register(Referral)
class ReferralAdmin(admin.ModelAdmin):
    list_display = (
        "patient",
        "referring_doctor",
        "referring_clinic",
        "referral_date",
        "status",
    )
    list_filter = ("status", "referral_date")
    search_fields = (
        "patient__patient_id",
        "patient__first_name",
        "patient__last_name",
        "referring_doctor",
        "referring_clinic",
        "reason",
    )
    readonly_fields = ("created_at", "updated_at")
    date_hierarchy = "referral_date"
