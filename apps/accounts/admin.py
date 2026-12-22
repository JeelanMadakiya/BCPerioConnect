from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import UserProfile

User = get_user_model()


class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    verbose_name_plural = "Clinic Profile"
    fk_name = "user"


class CustomUserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline,)
    list_display = (
        "username",
        "email",
        "first_name",
        "last_name",
        "get_role",
        "is_staff",
        "is_active",
    )
    list_select_related = ("profile",)

    @admin.display(description="Clinic Role")
    def get_role(self, obj):
        profile = getattr(obj, "profile", None)
        return profile.get_role_display() if profile else "-"


admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "role", "department", "phone", "is_verified", "updated_at")
    list_filter = ("role", "is_verified", "department")
    search_fields = (
        "user__username",
        "user__first_name",
        "user__last_name",
        "user__email",
        "department",
        "phone",
    )
    readonly_fields = ("created_at", "updated_at")
