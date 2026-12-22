from django.contrib import admin

from .models import Patient


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = (
        "patient_id",
        "first_name",
        "last_name",
        "gender",
        "phone",
        "email",
        "is_active",
        "created_at",
    )
    list_filter = ("gender", "is_active", "created_at")
    search_fields = ("patient_id", "first_name", "last_name", "phone", "email")
    readonly_fields = ("created_at", "updated_at")
    ordering = ("last_name", "first_name")
