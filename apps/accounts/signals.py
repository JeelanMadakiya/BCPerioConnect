from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import UserProfile


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def ensure_user_profile(sender, instance, created, **kwargs):
    """Automatically provision a UserProfile whenever a User is created."""
    if created:
        default_role = (
            UserProfile.Role.ADMIN if instance.is_superuser else UserProfile.Role.STAFF
        )
        UserProfile.objects.get_or_create(
            user=instance,
            defaults={"role": default_role, "is_verified": instance.is_superuser},
        )
