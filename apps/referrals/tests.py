from django.contrib import admin
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.patients.models import Patient
from apps.referrals.forms import ReferralForm
from apps.referrals.models import Referral

User = get_user_model()


class ReferralsModuleTests(TestCase):
    """Test Referrals access control, ORM model, form validation, and admin registration."""

    def setUp(self):
        self.user = User.objects.create_user(
            username="ref_tester",
            email="reftester@bcperio.in",
            password="ClinicPassword123!",
        )

    def test_anonymous_user_redirected(self):
        url = reverse("referrals:index")
        response = self.client.get(url)
        self.assertRedirects(response, f"{reverse('accounts:login')}?next={url}")

    def test_authenticated_access_and_model(self):
        patient = Patient.objects.create(
            patient_id="BCP-PAT-0301",
            first_name="Suresh",
            last_name="Kulkarni",
        )
        referral = Referral.objects.create(
            patient=patient,
            referring_doctor="Dr. Rajesh Joshi",
            referring_clinic="City Dental Care",
            reason="Periodontal pocket evaluation and implant consultation.",
        )
        self.assertIn("Suresh Kulkarni", str(referral))

        self.client.force_login(self.user)
        response = self.client.get(reverse("referrals:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Dr. Rajesh Joshi")
        self.assertEqual(response.context["pending_referrals"], 1)

    def test_referral_form_validation_and_admin_registration(self):
        invalid_form = ReferralForm(data={})
        self.assertFalse(invalid_form.is_valid())
        self.assertIn("patient", invalid_form.errors)
        self.assertIn("referring_doctor", invalid_form.errors)
        self.assertIn("reason", invalid_form.errors)
        self.assertIn(Referral, admin.site._registry)
