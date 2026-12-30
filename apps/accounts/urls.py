from django.urls import path

from . import views

app_name = "accounts"

urlpatterns = [
    path("", views.profile_view, name="index"),
    path("profile/", views.profile_view, name="profile"),
    path("login/", views.ClinicLoginView.as_view(), name="login"),
    path("logout/", views.ClinicLogoutView.as_view(), name="logout"),
    path("register/", views.register_view, name="register"),
    path(
        "password/change/",
        views.ClinicPasswordChangeView.as_view(),
        name="password_change",
    ),
]
