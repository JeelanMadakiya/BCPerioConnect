"""
Root URL configuration for BCPerioConnect.
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

# Configure Django Admin branding
admin.site.site_header = "BCPerioConnect Administration"
admin.site.site_title = "BCPerioConnect Admin"
admin.site.index_title = "Clinic Management Portal"

urlpatterns = [
    path("", include(("apps.core.urls", "core"), namespace="core")),
    path("accounts/", include(("apps.accounts.urls", "accounts"), namespace="accounts")),
    path(
        "treatments/",
        include(("apps.treatments.urls", "treatments"), namespace="treatments"),
    ),
    path(
        "appointments/",
        include(("apps.appointments.urls", "appointments"), namespace="appointments"),
    ),
    path("patients/", include(("apps.patients.urls", "patients"), namespace="patients")),
    path(
        "referrals/",
        include(("apps.referrals.urls", "referrals"), namespace="referrals"),
    ),
    path("staff/", include(("apps.staff.urls", "staff"), namespace="staff")),
    path("admin/", admin.site.urls),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])

# Custom HTTP error handlers (used when DEBUG=False)
handler400 = "apps.core.views.error_400"
handler403 = "apps.core.views.error_403"
handler404 = "apps.core.views.error_404"
handler500 = "apps.core.views.error_500"
