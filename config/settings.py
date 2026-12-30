"""
Django settings for BCPerioConnect Clinic Management System.
"""

import os
from pathlib import Path

from django.contrib.messages import constants as message_constants
from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

# Build paths inside the project like this: BASE_DIR / "subdir".
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from a local .env file if present.
load_dotenv(BASE_DIR / ".env")


def _get_bool_env(*names: str, default: bool = False) -> bool:
    for name in names:
        raw = os.getenv(name)
        if raw is not None:
            return raw.strip().lower() in {"1", "true", "yes", "on"}
    return default


# Core security settings (supports both SECRET_KEY/DEBUG and DJANGO_* prefixes)
DEBUG = _get_bool_env("DEBUG", "DJANGO_DEBUG", default=True)

_env_secret_key = (
    os.getenv("SECRET_KEY") or os.getenv("DJANGO_SECRET_KEY") or ""
).strip()
if _env_secret_key:
    if not DEBUG and (
        len(_env_secret_key) < 50 or _env_secret_key.startswith("django-insecure-")
    ):
        raise ImproperlyConfigured(
            "Production SECRET_KEY must be at least 50 characters and not use the "
            "'django-insecure-' prefix."
        )
    SECRET_KEY = _env_secret_key
elif DEBUG:
    # Local development fallback only. Production must set SECRET_KEY in .env.
    SECRET_KEY = "django-insecure-local-dev-only-set-secret-key-in-env"
else:
    raise ImproperlyConfigured(
        "SECRET_KEY environment variable is required when DEBUG is False."
    )

_raw_allowed_hosts = (
    os.getenv("ALLOWED_HOSTS")
    or os.getenv("DJANGO_ALLOWED_HOSTS")
    or "127.0.0.1,localhost"
)
ALLOWED_HOSTS = [
    host.strip() for host in _raw_allowed_hosts.split(",") if host.strip()
]

CSRF_TRUSTED_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "DJANGO_CSRF_TRUSTED_ORIGINS",
        "http://127.0.0.1:8000,http://localhost:8000",
    ).split(",")
    if origin.strip()
]


# Application definition
DJANGO_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
]

LOCAL_APPS = [
    "apps.core.apps.CoreConfig",
    "apps.accounts.apps.AccountsConfig",
    "apps.treatments.apps.TreatmentsConfig",
    "apps.appointments.apps.AppointmentsConfig",
    "apps.patients.apps.PatientsConfig",
    "apps.referrals.apps.ReferralsConfig",
    "apps.staff.apps.StaffConfig",
]

INSTALLED_APPS = DJANGO_APPS + LOCAL_APPS

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "apps.core.middleware.SecurityHeadersMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "django.template.context_processors.media",
                "apps.core.context_processors.clinic_context",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"


# Database (SQLite for local development)
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / os.getenv("SQLITE_DB_NAME", "db.sqlite3"),
    }
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# Cache (used for lightweight login/form rate limiting)
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "LOCATION": "bcperioconnect-local-cache",
    }
}


# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
        "OPTIONS": {"min_length": 8},
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# Authentication, Session & Security Headers
LOGIN_URL = "accounts:login"
LOGIN_REDIRECT_URL = "core:dashboard"
LOGOUT_REDIRECT_URL = "core:home"

SESSION_ENGINE = "django.contrib.sessions.backends.db"
SESSION_COOKIE_AGE = int(os.getenv("DJANGO_SESSION_COOKIE_AGE", 60 * 60 * 8))  # 8 hours
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"
SESSION_EXPIRE_AT_BROWSER_CLOSE = False

CSRF_COOKIE_HTTPONLY = True
CSRF_COOKIE_SAMESITE = "Lax"

# Always-on defense-in-depth HTTP headers
X_FRAME_OPTIONS = "DENY"
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = "same-origin"
SECURE_CROSS_ORIGIN_OPENER_POLICY = "same-origin"

# Request body & upload limits (5 MB) to mitigate DoS
DATA_UPLOAD_MAX_MEMORY_SIZE = 5 * 1024 * 1024
FILE_UPLOAD_MAX_MEMORY_SIZE = 5 * 1024 * 1024

# Rate-limiting defaults
AUTH_LOGIN_MAX_ATTEMPTS = int(os.getenv("AUTH_LOGIN_MAX_ATTEMPTS", 5))
AUTH_LOGIN_WINDOW_SECONDS = int(os.getenv("AUTH_LOGIN_WINDOW_SECONDS", 300))
PUBLIC_FORM_MAX_SUBMISSIONS = int(os.getenv("PUBLIC_FORM_MAX_SUBMISSIONS", 10))
PUBLIC_FORM_WINDOW_SECONDS = int(os.getenv("PUBLIC_FORM_WINDOW_SECONDS", 900))

if not DEBUG:
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_SSL_REDIRECT = _get_bool_env("SECURE_SSL_REDIRECT", default=True)
    SECURE_HSTS_SECONDS = int(os.getenv("SECURE_HSTS_SECONDS", 31536000))
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_HSTS_PRELOAD = True
    if _get_bool_env("USE_X_FORWARDED_PROTO", default=False):
        SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")


# Internationalization & Indian Localization
LANGUAGE_CODE = "en-in"
TIME_ZONE = "Asia/Kolkata"
USE_I18N = True
USE_TZ = True

DATE_FORMAT = "d M Y"
DATETIME_FORMAT = "d M Y, h:i A"
SHORT_DATE_FORMAT = "d/m/Y"


# Static files (CSS, JavaScript, Images)
STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"

# Media files (User-uploaded content)
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"


# Django Messages Framework (aligned with Bootstrap 5 alert classes)
MESSAGE_TAGS = {
    message_constants.DEBUG: "secondary",
    message_constants.INFO: "info",
    message_constants.SUCCESS: "success",
    message_constants.WARNING: "warning",
    message_constants.ERROR: "danger",
}


# Email configuration: console backend in local development, SMTP in production
if DEBUG:
    MAILERS = {
        "default": {
            "BACKEND": "django.core.mail.backends.console.EmailBackend",
        },
    }
else:
    MAILERS = {
        "default": {
            "BACKEND": "django.core.mail.backends.smtp.EmailBackend",
            "HOST": os.getenv("EMAIL_HOST", ""),
            "PORT": int(os.getenv("EMAIL_PORT", 587)),
            "USE_TLS": _get_bool_env("EMAIL_USE_TLS", default=True),
            "USER": os.getenv("EMAIL_HOST_USER", ""),
            "PASSWORD": os.getenv("EMAIL_HOST_PASSWORD", ""),
        },
    }


# Clinic Application Metadata
CLINIC_APP_NAME = os.getenv("CLINIC_NAME", "BCPerioConnect")
CLINIC_TAGLINE = os.getenv(
    "CLINIC_TAGLINE", "Periodontal Care & Dental Implant Specialty Clinic"
)
CLINIC_VERSION = "1.0"
