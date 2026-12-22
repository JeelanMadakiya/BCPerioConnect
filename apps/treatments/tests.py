from django.contrib import admin
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.treatments.forms import TreatmentForm
from apps.treatments.models import Treatment

User = get_user_model()


class TreatmentsModuleTests(TestCase):
    """Test Treatments access control, ORM model, form validation, and admin registration."""

    def setUp(self):
        self.user = User.objects.create_user(
            username="treat_tester",
            email="treattester@bcperio.in",
            password="ClinicPassword123!",
        )

    def test_anonymous_user_redirected(self):
        url = reverse("treatments:index")
        response = self.client.get(url)
        self.assertRedirects(response, f"{reverse('accounts:login')}?next={url}")

    def test_authenticated_access_and_model(self):
        treatment = Treatment.objects.create(
            code="PERIO-101",
            name="Comprehensive Periodontal Evaluation",
            category=Treatment.Category.DIAGNOSTIC,
            default_duration_minutes=45,
        )
        self.assertIn("PERIO-101", str(treatment))

        self.client.force_login(self.user)
        response = self.client.get(reverse("treatments:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "PERIO-101")
        self.assertEqual(response.context["total_treatments"], 1)

    def test_treatment_form_validation_and_admin_registration(self):
        invalid_form = TreatmentForm(data={"code": "", "name": ""})
        self.assertFalse(invalid_form.is_valid())
        self.assertIn("code", invalid_form.errors)
        self.assertIn("name", invalid_form.errors)
        self.assertIn(Treatment, admin.site._registry)
