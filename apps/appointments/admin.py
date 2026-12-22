from django.contrib import admin

from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        "patient",
        "staff_member",
        "treatment",
        "scheduled_at",
        "status",
    )
    list_filter = ("status", "scheduled_at", "staff_member")
    search_fields = (
        "patient__patient_id",
        "patient__first_name",
        "patient__last_name",
        "staff_member__first_name",
        "staff_member__last_name",
        "notes",
    )
    readonly_fields = ("created_at", "updated_at")
    date_hierarchy = "scheduled_at"
