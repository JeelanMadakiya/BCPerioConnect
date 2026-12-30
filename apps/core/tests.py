from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import Client, RequestFactory, TestCase, override_settings
from django.urls import reverse

from apps.core import views as core_views
from apps.core.security import sanitize_for_log
from apps.patients.models import Patient
from apps.treatments.models import Treatment

User = get_user_model()


class CoreConfigurationAndDashboardTests(TestCase):
    """Verify Week 1 project configuration, protected dashboard, navigation, and error handlers."""

    def test_project_settings_configuration(self):
        expected_apps = [
            "apps.core.apps.CoreConfig",
            "apps.accounts.apps.AccountsConfig",
            "apps.treatments.apps.TreatmentsConfig",
            "apps.appointments.apps.AppointmentsConfig",
            "apps.patients.apps.PatientsConfig",
            "apps.referrals.apps.ReferralsConfig",
            "apps.staff.apps.StaffConfig",
        ]
        for app_cfg in expected_apps:
            self.assertIn(app_cfg, settings.INSTALLED_APPS)

        self.assertEqual(
            settings.DATABASES["default"]["ENGINE"],
            "django.db.backends.sqlite3",
        )
        self.assertEqual(settings.TIME_ZONE, "Asia/Kolkata")
        self.assertEqual(settings.LANGUAGE_CODE, "en-in")
        self.assertIn("django.middleware.csrf.CsrfViewMiddleware", settings.MIDDLEWARE)
        self.assertTrue(settings.STATIC_URL)
        self.assertTrue(settings.STATICFILES_DIRS)
        self.assertTrue(settings.STATIC_ROOT)
        self.assertTrue(settings.MEDIA_URL)
        self.assertTrue(settings.MEDIA_ROOT)
        self.assertTrue(settings.SECRET_KEY)
        # Ensure no custom application conflicts with django.contrib.admin
        self.assertIn("django.contrib.admin", settings.INSTALLED_APPS)
        self.assertNotIn("apps.admin", settings.INSTALLED_APPS)

    def test_static_and_media_paths_configured_on_disk(self):
        self.assertTrue(settings.STATICFILES_DIRS[0].exists())
        self.assertTrue((settings.STATICFILES_DIRS[0] / "css" / "style.css").exists())
        self.assertTrue(
            (settings.STATICFILES_DIRS[0] / "css" / "responsive.css").exists()
        )
        self.assertTrue((settings.STATICFILES_DIRS[0] / "js" / "main.js").exists())
        self.assertTrue(settings.MEDIA_ROOT.exists())

    def test_dashboard_requires_authentication(self):
        url = reverse("core:dashboard")
        response = self.client.get(url)
        self.assertRedirects(response, f"{reverse('accounts:login')}?next={url}")

    def test_dashboard_renders_live_orm_counts_for_authenticated_user(self):
        user = User.objects.create_user(
            username="dr_mehta",
            email="mehta@bcperio.in",
            password="ClinicPassword123!",
            first_name="Aarav",
            last_name="Mehta",
        )
        Patient.objects.create(
            patient_id="BCP-PAT-0001",
            first_name="Riya",
            last_name="Sharma",
        )
        self.client.force_login(user)

        response = self.client.get(reverse("core:dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "core/dashboard.html")
        self.assertTemplateUsed(response, "base.html")
        self.assertContains(response, "Welcome, Aarav Mehta")
        self.assertIsNotNone(response.context["module_counts"])
        self.assertEqual(response.context["module_counts"]["patients"], 1)

    def test_all_seven_module_routes_accessible_when_authenticated(self):
        user = User.objects.create_user(
            username="clinic_user",
            email="user@bcperio.in",
            password="ClinicPassword123!",
        )
        self.client.force_login(user)

        route_names = [
            "core:dashboard",
            "accounts:index",
            "accounts:profile",
            "treatments:index",
            "appointments:index",
            "patients:index",
            "referrals:index",
            "staff:index",
        ]
        for route_name in route_names:
            with self.subTest(route=route_name):
                response = self.client.get(reverse(route_name))
                self.assertEqual(response.status_code, 200)

    def test_custom_error_views(self):
        factory = RequestFactory()
        request = factory.get("/non-existent-route/")
        request.user = User()

        self.assertEqual(
            core_views.error_400(request, Exception("bad request")).status_code, 400
        )
        self.assertEqual(
            core_views.error_403(request, Exception("forbidden")).status_code, 403
        )
        self.assertEqual(
            core_views.error_404(request, Exception("not found")).status_code, 404
        )
        self.assertEqual(core_views.error_500(request).status_code, 500)


class PublicClinicWebsiteTests(TestCase):
    """Test Week 2 public clinic website pages, links, ORM integration, and contact form."""

    def setUp(self):
        cache.clear()

    def tearDown(self):
        cache.clear()

    PUBLIC_ROUTES = [
        ("core:home", "public/home.html"),
        ("core:about", "public/about.html"),
        ("core:periodontal_services", "public/periodontal_services.html"),
        ("core:dental_implants", "public/dental_implants.html"),
        ("core:treatment_information", "public/treatment_information.html"),
        ("core:contact", "public/contact.html"),
        ("core:patient_information", "public/patient_information.html"),
    ]

    def test_all_seven_public_pages_accessible_anonymously(self):
        for route_name, expected_template in self.PUBLIC_ROUTES:
            with self.subTest(route=route_name):
                response = self.client.get(reverse(route_name))
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, expected_template)
                self.assertTemplateUsed(response, "public/base_public.html")
                self.assertTemplateUsed(response, "base.html")
                self.assertTemplateUsed(response, "components/navbar.html")
                self.assertTemplateUsed(response, "components/footer.html")
                self.assertContains(response, "BCPerioConnect")
                self.assertContains(response, reverse("appointments:request"))
                self.assertContains(response, reverse("accounts:register"))

    def test_homepage_contains_all_required_sections(self):
        response = self.client.get(reverse("core:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Focused Periodontal Care")
        self.assertContains(response, "Periodontal Services Overview")
        self.assertContains(response, "Understanding Dental Implants")
        self.assertContains(response, "Featured Treatment Information")
        self.assertContains(response, "Why Choose BCPerioConnect")
        self.assertContains(response, "Preparing for Your Clinic Visit")
        self.assertContains(response, "Contact &amp; Clinic Hours")

    def test_public_treatment_pages_display_active_orm_treatments(self):
        Treatment.objects.create(
            code="PERIO-105",
            name="Periodontal Pocket Evaluation",
            category=Treatment.Category.DIAGNOSTIC,
            description="Detailed gum evaluation.",
            is_active=True,
        )
        Treatment.objects.create(
            code="IMP-201",
            name="Single Dental Implant Consultation",
            category=Treatment.Category.IMPLANTOLOGY,
            description="Implant suitability assessment.",
            is_active=True,
        )
        Treatment.objects.create(
            code="PERIO-999",
            name="Inactive Draft Procedure",
            category=Treatment.Category.SURGICAL,
            is_active=False,
        )

        perio_resp = self.client.get(reverse("core:periodontal_services"))
        self.assertContains(perio_resp, "PERIO-105")
        self.assertNotContains(perio_resp, "PERIO-999")

        implant_resp = self.client.get(reverse("core:dental_implants"))
        self.assertContains(implant_resp, "IMP-201")

        info_resp = self.client.get(reverse("core:treatment_information"))
        self.assertContains(info_resp, "PERIO-105")
        self.assertContains(info_resp, "IMP-201")
        self.assertNotContains(info_resp, "PERIO-999")

    def test_contact_form_prefills_subject_from_query_string(self):
        response = self.client.get(
            f"{reverse('core:contact')}?subject=Appointment+Request"
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["form"].initial["subject"], "Appointment Request")

    def test_contact_form_accepts_valid_submission(self):
        response = self.client.post(
            reverse("core:contact"),
            {
                "name": "Priya Nair",
                "email": "priya.nair@example.com",
                "phone": "+91 98765 43210",
                "subject": "General Consultation Question",
                "message": "I would like to know what documents to bring for an initial visit.",
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "recorded locally for development review")
        self.assertContains(response, "Outbound email delivery is not configured")

    def test_contact_form_rejects_empty_and_invalid_inputs(self):
        contact_url = reverse("core:contact")

        # Empty submission
        empty_resp = self.client.post(contact_url, {})
        self.assertEqual(empty_resp.status_code, 200)
        empty_errors = empty_resp.context["form"].errors
        for field in ("name", "email", "phone", "subject", "message"):
            self.assertIn(field, empty_errors)

        # Invalid email, invalid phone, short message
        invalid_resp = self.client.post(
            contact_url,
            {
                "name": "A",
                "email": "not-an-email",
                "phone": "abc-123",
                "subject": "Hi",
                "message": "Too short",
            },
        )
        self.assertEqual(invalid_resp.status_code, 200)
        invalid_errors = invalid_resp.context["form"].errors
        for field in ("name", "email", "phone", "subject", "message"):
            self.assertIn(field, invalid_errors)

        # Excessively long inputs
        long_resp = self.client.post(
            contact_url,
            {
                "name": "N" * 120,
                "email": f"{'a' * 145}@example.com",
                "phone": "9" * 25,
                "subject": "S" * 180,
                "message": "M" * 2100,
            },
        )
        self.assertEqual(long_resp.status_code, 200)
        long_errors = long_resp.context["form"].errors
        for field in ("name", "email", "phone", "subject", "message"):
            self.assertIn(field, long_errors)

    def test_contact_form_enforces_csrf_protection(self):
        csrf_client = Client(enforce_csrf_checks=True)
        response = csrf_client.post(
            reverse("core:contact"),
            {
                "name": "CSRF Test",
                "email": "csrf@example.com",
                "phone": "+91 98765 43210",
                "subject": "CSRF Check",
                "message": "Testing CSRF enforcement on public contact form.",
            },
        )
        self.assertEqual(response.status_code, 403)

    def test_contact_form_honeypot_rejects_bot_submission(self):
        response = self.client.post(
            reverse("core:contact"),
            {
                "website": "https://spam-bot.invalid",
                "name": "Bot User",
                "email": "bot@example.com",
                "phone": "+91 98765 43210",
                "subject": "Automated Spam",
                "message": "This automated message should be rejected by the honeypot.",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("website", response.context["form"].errors)

    @override_settings(PUBLIC_FORM_MAX_SUBMISSIONS=2)
    def test_contact_form_rate_limiting_returns_429(self):
        payload = {
            "name": "Rate Test",
            "email": "rate@example.com",
            "phone": "+91 98765 43210",
            "subject": "General Question",
            "message": "Checking rate limiting behavior on public inquiry endpoint.",
        }
        url = reverse("core:contact")
        self.assertEqual(self.client.post(url, payload).status_code, 302)
        self.assertEqual(self.client.post(url, payload).status_code, 302)
        blocked = self.client.post(url, payload)
        self.assertEqual(blocked.status_code, 429)

    def test_security_headers_and_private_cache_control(self):
        public_resp = self.client.get(reverse("core:home"))
        self.assertEqual(public_resp["X-Frame-Options"], "DENY")
        self.assertEqual(public_resp["X-Content-Type-Options"], "nosniff")
        self.assertEqual(public_resp["Referrer-Policy"], "same-origin")
        self.assertEqual(public_resp["Cross-Origin-Opener-Policy"], "same-origin")
        self.assertIn("frame-ancestors 'none'", public_resp["Content-Security-Policy"])
        self.assertIn("object-src 'none'", public_resp["Content-Security-Policy"])
        self.assertIn("camera=()", public_resp["Permissions-Policy"])

        user = User.objects.create_user(
            username="sec_user",
            email="sec@bcperio.in",
            password="ClinicPassword123!",
        )
        self.client.force_login(user)
        private_resp = self.client.get(reverse("core:dashboard"))
        self.assertIn("no-store", private_resp["Cache-Control"])
        self.assertEqual(private_resp["Pragma"], "no-cache")

    def test_sanitize_for_log_strips_crlf_injection(self):
        dirty = "Alice\r\nFAKE LOG ENTRY\t\x00Admin"
        cleaned = sanitize_for_log(dirty)
        self.assertNotIn("\r", cleaned)
        self.assertNotIn("\n", cleaned)
        self.assertEqual(cleaned, "Alice FAKE LOG ENTRY Admin")
