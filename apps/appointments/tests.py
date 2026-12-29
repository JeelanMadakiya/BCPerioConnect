from django.contrib import admin
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.appointments.forms import AppointmentForm
from apps.appointments.models import Appointment
from apps.patients.models import Patient
from apps.staff.models import StaffMember
from apps.treatments.models import Treatment

User = get_user_model()


class AppointmentsModuleTests(TestCase):
    """Test Appointments access control, ORM relations, form validation, and admin registration."""

    def setUp(self):
        self.user = User.objects.create_user(
            username="appt_tester",
            email="appttester@bcperio.in",
            password="ClinicPassword123!",
        )

    def test_anonymous_user_redirected(self):
        url = reverse("appointments:index")
        response = self.client.get(url)
        self.assertRedirects(response, f"{reverse('accounts:login')}?next={url}")

    def test_public_appointment_request_page_loads_and_preserves_protection(self):
        response = self.client.get(reverse("appointments:request"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "appointments/request.html")
        self.assertTemplateUsed(response, "public/base_public.html")
        self.assertContains(response, "Request an Appointment")
        self.assertContains(response, reverse("accounts:register"))
        self.assertContains(response, reverse("core:contact"))

    def test_authenticated_access_and_relational_model(self):
        patient = Patient.objects.create(
            patient_id="BCP-PAT-0201",
            first_name="Vikram",
            last_name="Rao",
        )
        staff_member = StaffMember.objects.create(
            employee_id="BCP-STF-001",
            first_name="Meera",
            last_name="Nair",
            role=StaffMember.Role.PERIODONTIST,
        )
        treatment = Treatment.objects.create(
            code="PERIO-202",
            name="Scaling and Root Planing",
            category=Treatment.Category.PREVENTIVE,
        )
        appt = Appointment.objects.create(
            patient=patient,
            staff_member=staff_member,
            treatment=treatment,
            scheduled_at=timezone.now(),
            status=Appointment.Status.CONFIRMED,
        )
        self.assertIn("Vikram Rao", str(appt))

        self.client.force_login(self.user)
        response = self.client.get(reverse("appointments:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Vikram Rao")
        self.assertEqual(response.context["confirmed_appointments"], 1)

    def test_appointment_form_validation_and_admin_registration(self):
        invalid_form = AppointmentForm(data={})
        self.assertFalse(invalid_form.is_valid())
        self.assertIn("patient", invalid_form.errors)
        self.assertIn("scheduled_at", invalid_form.errors)
        self.assertIn(Appointment, admin.site._registry)
