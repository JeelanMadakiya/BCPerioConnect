from django.contrib import admin
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.staff.forms import StaffMemberForm
from apps.staff.models import StaffMember

User = get_user_model()


class StaffModuleTests(TestCase):
    """Test Staff access control, ORM model, form validation, and admin registration."""

    def setUp(self):
        self.user = User.objects.create_user(
            username="staff_tester",
            email="stafftester@bcperio.in",
            password="ClinicPassword123!",
        )

    def test_anonymous_user_redirected(self):
        url = reverse("staff:index")
        response = self.client.get(url)
        self.assertRedirects(response, f"{reverse('accounts:login')}?next={url}")

    def test_authenticated_access_and_model(self):
        member = StaffMember.objects.create(
            employee_id="BCP-STF-010",
            first_name="Priya",
            last_name="Menon",
            role=StaffMember.Role.HYGIENIST,
            department="Periodontics",
        )
        self.assertEqual(member.full_name, "Priya Menon")
        self.assertIn("Dental Hygienist", str(member))

        self.client.force_login(self.user)
        response = self.client.get(reverse("staff:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "BCP-STF-010")
        self.assertEqual(response.context["active_staff"], 1)

    def test_staff_form_validation_and_admin_registration(self):
        invalid_form = StaffMemberForm(data={"employee_id": "", "email": "bad"})
        self.assertFalse(invalid_form.is_valid())
        self.assertIn("employee_id", invalid_form.errors)
        self.assertIn("first_name", invalid_form.errors)
        self.assertIn("email", invalid_form.errors)
        self.assertIn(StaffMember, admin.site._registry)
