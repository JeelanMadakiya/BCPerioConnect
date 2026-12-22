from django.conf import settings
from django.db import models

from apps.core.models import TimeStampedModel


class StaffMember(TimeStampedModel):
    """Foundational clinic staff profile model."""

    class Role(models.TextChoices):
        PERIODONTIST = "periodontist", "Periodontist"
        DENTIST = "dentist", "Dentist"
        HYGIENIST = "hygienist", "Dental Hygienist"
        ASSISTANT = "assistant", "Dental Assistant"
        RECEPTIONIST = "receptionist", "Receptionist"
        MANAGER = "manager", "Clinic Manager"

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="staff_member",
    )
    employee_id = models.CharField(
        max_length=24,
        unique=True,
        help_text="Unique staff identifier (e.g., BCP-STF-001).",
    )
    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80)
    role = models.CharField(max_length=32, choices=Role.choices, default=Role.ASSISTANT)
    department = models.CharField(max_length=100, default="Periodontics")
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Staff Member"
        verbose_name_plural = "Staff Members"
        ordering = ["last_name", "first_name"]

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}".strip()

    def __str__(self) -> str:
        return f"{self.full_name} - {self.get_role_display()}"
