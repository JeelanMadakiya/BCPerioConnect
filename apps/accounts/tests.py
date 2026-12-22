from django.contrib import admin
from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse

from apps.accounts.models import UserProfile

User = get_user_model()


class AccountsAuthenticationAndAccessTests(TestCase):
    """Test login, logout, registration, profile updates, CSRF, and admin access control."""

    def setUp(self):
        self.password = "ClinicSecure#2026"
        self.user = User.objects.create_user(
            username="dr_patel",
            email="patel@bcperio.in",
            password=self.password,
            first_name="Neha",
            last_name="Patel",
        )
        self.admin_user = User.objects.create_superuser(
            username="clinic_admin",
            email="admin@bcperio.in",
            password=self.password,
        )

    def test_user_profile_auto_created_by_signal(self):
        self.assertTrue(UserProfile.objects.filter(user=self.user).exists())
        self.assertEqual(self.user.profile.role, UserProfile.Role.STAFF)
        self.assertEqual(self.admin_user.profile.role, UserProfile.Role.ADMIN)
        self.assertTrue(self.admin_user.profile.is_verified)

    def test_login_page_loads(self):
        response = self.client.get(reverse("accounts:login"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "accounts/login.html")
        self.assertContains(response, "csrfmiddlewaretoken")

    def test_valid_login_and_logout_flow(self):
        login_url = reverse("accounts:login")
        response = self.client.post(
            login_url,
            {"username": "dr_patel", "password": self.password},
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["user"].is_authenticated)
        self.assertContains(response, "Welcome back, Neha Patel.")

        # GET on logout is disallowed (POST-only for CSRF safety)
        get_logout = self.client.get(reverse("accounts:logout"))
        self.assertEqual(get_logout.status_code, 405)

        # POST on logout signs the user out cleanly
        post_logout = self.client.post(reverse("accounts:logout"), follow=True)
        self.assertEqual(post_logout.status_code, 200)
        self.assertFalse(post_logout.context["user"].is_authenticated)
        self.assertContains(post_logout, "You have been signed out safely.")

    def test_invalid_login_credentials_rejected(self):
        response = self.client.post(
            reverse("accounts:login"),
            {"username": "dr_patel", "password": "WrongPassword!"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context["user"].is_authenticated)
        self.assertContains(response, "Invalid username or password")

    def test_login_required_fields_validation(self):
        response = self.client.post(
            reverse("accounts:login"),
            {"username": "", "password": ""},
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("username", response.context["form"].errors)
        self.assertIn("password", response.context["form"].errors)

    def test_csrf_protection_enforced(self):
        csrf_client = Client(enforce_csrf_checks=True)
        response = csrf_client.post(
            reverse("accounts:login"),
            {"username": "dr_patel", "password": self.password},
        )
        self.assertEqual(response.status_code, 403)

    def test_registration_valid_and_invalid_inputs(self):
        register_url = reverse("accounts:register")
        self.assertEqual(self.client.get(register_url).status_code, 200)

        # Invalid submission: duplicate email, invalid phone, mismatched passwords
        bad_response = self.client.post(
            register_url,
            {
                "username": "new_hygienist",
                "first_name": "Kiran",
                "last_name": "Desai",
                "email": "patel@bcperio.in",
                "role": UserProfile.Role.HYGIENIST,
                "department": "Hygiene",
                "phone": "abc-invalid",
                "password1": "StrongClinic#2026",
                "password2": "Mismatch#2026",
            },
        )
        self.assertEqual(bad_response.status_code, 200)
        form_errors = bad_response.context["form"].errors
        self.assertIn("email", form_errors)
        self.assertIn("phone", form_errors)
        self.assertIn("password2", form_errors)

        # Valid submission
        good_response = self.client.post(
            register_url,
            {
                "username": "new_hygienist",
                "first_name": "Kiran",
                "last_name": "Desai",
                "email": "kiran@bcperio.in",
                "role": UserProfile.Role.HYGIENIST,
                "department": "Periodontal Hygiene",
                "phone": "+91 98201 11223",
                "password1": "StrongClinic#2026",
                "password2": "StrongClinic#2026",
            },
            follow=True,
        )
        self.assertEqual(good_response.status_code, 200)
        created_user = User.objects.get(username="new_hygienist")
        self.assertEqual(created_user.profile.role, UserProfile.Role.HYGIENIST)
        self.assertEqual(created_user.profile.department, "Periodontal Hygiene")

    def test_protected_profile_redirects_anonymous_user(self):
        for route in ("accounts:index", "accounts:profile"):
            url = reverse(route)
            response = self.client.get(url)
            self.assertRedirects(response, f"{reverse('accounts:login')}?next={url}")

    def test_authenticated_user_can_update_profile_with_validation(self):
        self.client.force_login(self.user)
        profile_url = reverse("accounts:profile")

        # Invalid phone rejected
        bad_resp = self.client.post(
            profile_url,
            {
                "first_name": "Neha",
                "last_name": "Patel",
                "email": "patel@bcperio.in",
                "department": "Periodontics",
                "phone": "not-a-phone",
            },
        )
        self.assertEqual(bad_resp.status_code, 200)
        self.assertIn("phone", bad_resp.context["profile_form"].errors)

        # Valid update saved
        good_resp = self.client.post(
            profile_url,
            {
                "first_name": "Neha",
                "last_name": "Patel-Shah",
                "email": "patel@bcperio.in",
                "department": "Implantology",
                "phone": "+91 98765 43210",
            },
            follow=True,
        )
        self.assertEqual(good_resp.status_code, 200)
        self.user.refresh_from_db()
        self.user.profile.refresh_from_db()
        self.assertEqual(self.user.last_name, "Patel-Shah")
        self.assertEqual(self.user.profile.department, "Implantology")

    def test_admin_panel_access_control_and_registration(self):
        admin_url = reverse("admin:index")

        # Anonymous redirected to admin login
        anon_resp = self.client.get(admin_url)
        self.assertEqual(anon_resp.status_code, 302)
        self.assertIn("/admin/login/", anon_resp["Location"])

        # Standard non-staff user denied access to admin
        self.client.force_login(self.user)
        non_staff_resp = self.client.get(admin_url)
        self.assertEqual(non_staff_resp.status_code, 302)
        self.assertIn("/admin/login/", non_staff_resp["Location"])

        # Superuser can access admin
        self.client.force_login(self.admin_user)
        admin_resp = self.client.get(admin_url)
        self.assertEqual(admin_resp.status_code, 200)
        self.assertContains(admin_resp, "BCPerioConnect Administration")
        self.assertIn(UserProfile, admin.site._registry)
