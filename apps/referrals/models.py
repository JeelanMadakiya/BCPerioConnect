from django.db import models
from django.utils import timezone

from apps.core.models import TimeStampedModel


class Referral(TimeStampedModel):
    """Foundational patient referral record from external or internal clinicians."""

    class Status(models.TextChoices):
        PENDING = "pending", "Pending Review"
        ACCEPTED = "accepted", "Accepted"
        SCHEDULED = "scheduled", "Consultation Scheduled"
        COMPLETED = "completed", "Completed"
        DECLINED = "declined", "Declined"

    patient = models.ForeignKey(
        "patients.Patient",
        on_delete=models.CASCADE,
        related_name="referrals",
    )
    referring_doctor = models.CharField(max_length=120)
    referring_clinic = models.CharField(max_length=150, blank=True)
    reason = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )
    referral_date = models.DateField(default=timezone.localdate)

    class Meta:
        verbose_name = "Patient Referral"
        verbose_name_plural = "Patient Referrals"
        ordering = ["-referral_date", "-created_at"]

    def __str__(self) -> str:
        return f"Referral for {self.patient.full_name} by {self.referring_doctor}"
