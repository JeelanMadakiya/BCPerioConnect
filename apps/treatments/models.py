from django.db import models

from apps.core.models import TimeStampedModel


class Treatment(TimeStampedModel):
    """Foundational periodontal treatment catalog entry."""

    class Category(models.TextChoices):
        DIAGNOSTIC = "diagnostic", "Diagnostic & Evaluation"
        PREVENTIVE = "preventive", "Preventive & Hygiene"
        SURGICAL = "surgical", "Periodontal Surgery"
        IMPLANTOLOGY = "implantology", "Dental Implantology"
        MAINTENANCE = "maintenance", "Periodontal Maintenance"

    code = models.CharField(
        max_length=24,
        unique=True,
        help_text="Clinical treatment code (e.g., PERIO-101).",
    )
    name = models.CharField(max_length=150)
    category = models.CharField(
        max_length=32,
        choices=Category.choices,
        default=Category.DIAGNOSTIC,
    )
    description = models.TextField(blank=True)
    default_duration_minutes = models.PositiveSmallIntegerField(
        default=30,
        help_text="Standard chair time in minutes.",
    )
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Treatment"
        verbose_name_plural = "Treatments"
        ordering = ["code", "name"]

    def __str__(self) -> str:
        return f"{self.code} - {self.name}"
