from django.conf import settings
from django.db import models

from apps.core.models import TimeStampedModel


class UserProfile(TimeStampedModel):
    """Extended clinic account profile linked to Django's built-in User model."""

    class Role(models.TextChoices):
        ADMIN = "admin", "Clinic Administrator"
        PERIODONTIST = "periodontist", "Periodontist"
        DENTIST = "dentist", "Dentist"
        HYGIENIST = "hygienist", "Dental Hygienist"
        RECEPTIONIST = "receptionist", "Receptionist"
        STAFF = "staff", "General Staff"

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    role = models.CharField(
        max_length=32,
        choices=Role.choices,
        default=Role.STAFF,
    )
    phone = models.CharField(max_length=20, blank=True)
    department = models.CharField(max_length=100, blank=True)
    is_verified = models.BooleanField(default=False)

    class Meta:
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"
        ordering = ["user__username"]

    def __str__(self) -> str:
        display_name = self.user.get_full_name() or self.user.username
        return f"{display_name} ({self.get_role_display()})"
