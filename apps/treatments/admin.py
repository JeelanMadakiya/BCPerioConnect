from django.contrib import admin

from .models import Treatment


@admin.register(Treatment)
class TreatmentAdmin(admin.ModelAdmin):
    list_display = (
        "code",
        "name",
        "category",
        "default_duration_minutes",
        "is_active",
        "updated_at",
    )
    list_filter = ("category", "is_active")
    search_fields = ("code", "name", "description")
    readonly_fields = ("created_at", "updated_at")
    ordering = ("code",)
