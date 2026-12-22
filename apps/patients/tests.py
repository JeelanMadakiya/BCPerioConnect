from django.contrib import admin
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.patients.forms import PatientForm
from apps.patients.models import Patient

User = get_user_model()


class PatientsModuleTests(TestCase):
    """Test Patients access control, ORM model, form validation, and admin registration."""

    def setUp(self):
        self.user = User.objects.create_user(
            username="pat_tester",
            email="pattester@bcperio.in",
            password="ClinicPassword123!",
        )

    def test_anonymous_user_redirected(self):
        url = reverse("patients:index")
        response = self.client.get(url)
        self.assertRedirects(response, f"{reverse('accounts:login')}?next={url}")

    def test_authenticated_access_and_model(self):
        patient = Patient.objects.create(
            patient_id="BCP-PAT-0101",
            first_name="Ananya",
            last_name="Verma",
            gender=Patient.Gender.FEMALE,
            phone="+91 98111 22334",
            email="ananya@example.com",
        )
        self.assertEqual(patient.full_name, "Ananya Verma")
        self.assertIn("BCP-PAT-0101", str(patient))

        self.client.force_login(self.user)
        response = self.client.get(reverse("patients:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "BCP-PAT-0101")
        self.assertEqual(response.context["total_patients"], 1)

    def test_patient_form_validation_and_admin_registration(self):
        invalid_form = PatientForm(data={"patient_id": "", "email": "not-an-email"})
        self.assertFalse(invalid_form.is_valid())
        self.assertIn("patient_id", invalid_form.errors)
        self.assertIn("first_name", invalid_form.errors)
        self.assertIn("email", invalid_form.errors)
        self.assertIn(Patient, admin.site._registry)
