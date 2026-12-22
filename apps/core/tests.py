from django.conf import settings
from django.contrib.auth import get_user_model
from django.test import RequestFactory, TestCase
from django.urls import reverse

from apps.core import views as core_views
from apps.patients.models import Patient

User = get_user_model()


class CoreConfigurationAndDashboardTests(TestCase):
    """Verify project configuration, dashboard rendering, navigation, and error handlers."""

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
        self.assertTrue(settings.MEDIA_URL)

    def test_dashboard_renders_for_anonymous_user(self):
        response = self.client.get(reverse("core:dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "core/dashboard.html")
        self.assertTemplateUsed(response, "base.html")
        self.assertContains(response, "BCPerioConnect")
        self.assertContains(response, "Clinic Modules")
        self.assertContains(response, "Quick Access")
        self.assertContains(response, "System Information")
        self.assertContains(response, "Asia/Kolkata")
        self.assertIsNone(response.context["module_counts"])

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
