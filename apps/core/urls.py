from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path(
        "periodontal-services/",
        views.periodontal_services,
        name="periodontal_services",
    ),
    path("dental-implants/", views.dental_implants, name="dental_implants"),
    path(
        "treatment-information/",
        views.treatment_information,
        name="treatment_information",
    ),
    path("contact/", views.contact, name="contact"),
    path(
        "patient-information/",
        views.patient_information,
        name="patient_information",
    ),
    path("dashboard/", views.dashboard, name="dashboard"),
]
