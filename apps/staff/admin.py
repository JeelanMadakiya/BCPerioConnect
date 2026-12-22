from django.contrib import admin

from .models import StaffMember


@admin.register(StaffMember)
class StaffMemberAdmin(admin.ModelAdmin):
    list_display = (
        "employee_id",
        "first_name",
        "last_name",
        "role",
        "department",
        "phone",
        "is_active",
    )
    list_filter = ("role", "department", "is_active")
    search_fields = (
        "employee_id",
        "first_name",
        "last_name",
        "email",
        "phone",
        "department",
    )
    readonly_fields = ("created_at", "updated_at")
    ordering = ("last_name", "first_name")
