# BC Perio Connect – Dental Clinic and Patient Management System

## Submission Summary

```text
Project Name:
BC Perio Connect – Dental Clinic and Patient Management System

Week 1 – Project Initialization and Django Setup

GitHub Repository:
[To be added manually by me]

Week 2 – Public Website and Dental Treatment Information

GitHub Repository:
[To be added manually by me]
```

---

## 1. Project Overview

**BCPerioConnect** (**BC Perio Connect – Dental Clinic and Patient Management System**) is a modular web-based clinic management platform and public dental clinic website built with Python and Django using the Model-View-Template (MVT) architecture.

The platform separates public patient education and clinic information (accessible without login) from protected internal clinic management modules (accessible only to authenticated staff/users and administrators).

---

## 2. Week 1 and Week 2 Implementation

### Week 1 – Project Initialization and Django Setup
- Initialized the `BCPerioConnect` Django project (`config/`) and seven modular apps inside `apps/`: `core`, `accounts`, `treatments`, `appointments`, `patients`, `referrals`, and `staff`.
- Configured SQLite database, Django ORM foundational models, Django Admin branding and model registrations, session authentication (`login`, `logout`, `register`, `profile`), CSRF protection, `Asia/Kolkata` timezone, Indian English (`en-in`) localization, static/media handling, and the internal management dashboard.

### Week 1 Company Review Corrections Applied
- **Environment Configuration:** Added `.env.example` (placeholder values), local `.env` (excluded via `.gitignore`), `requirements.txt`, and environment-driven `SECRET_KEY` and `DEBUG` loading in `config/settings.py` (supporting both `SECRET_KEY`/`DEBUG` and `DJANGO_SECRET_KEY`/`DJANGO_DEBUG`).
- **Admin Naming Conflict Check:** Confirmed no custom application is named `admin`; Django's built-in `django.contrib.admin` remains conflict-free and fully operational at `/admin/`.
- **Application Organization Review:** Evaluated grouping `appointments`, `patients`, and `referrals` under a combined clinic app. Because each app already has clean applied migrations, relational ForeignKeys, dedicated tests, and active URL namespaces, the existing modular `apps/` structure was intentionally preserved to avoid unnecessary refactoring or migration breakage.
- **Core Testing Priorities:** Verified Django server startup, URL routing, static file loading, media file configuration/serving, and responsive layouts.

### Week 2 – Public Website and Dental Treatment Information
- Implemented all **7 public clinic website pages** accessible without login:
  1. Home (`/`)
  2. About the Clinic (`/about/`)
  3. Periodontal Services (`/periodontal-services/`)
  4. Dental Implants (`/dental-implants/`)
  5. Treatment Information (`/treatment-information/`)
  6. Contact (`/contact/`)
  7. Patient Information (`/patient-information/`)
- Built reusable responsive navigation (`templates/components/navbar.html`), global footer (`templates/components/footer.html`), and alert components (`templates/components/messages.html`) extending `templates/base.html` via `templates/public/base_public.html`.
- Added centralized configurable clinic content in `apps/core/clinic_config.py` (overridable via `.env`), active `Treatment` ORM integration on public treatment pages, and clearly labeled vector image placeholders in `static/images/`.
- Implemented a CSRF-protected Django contact form (`ContactInquiryForm`) with strict validation and safe local-development logging (honestly stating that outbound email delivery is not configured locally).
- Connected public **Request an Appointment** CTAs to `/appointments/request/` (within the existing `apps/appointments` app) and **Patient Registration** CTAs to `/accounts/register/`, while keeping `/dashboard/` and all internal modules protected by `@login_required`.

---

## 3. Technology Stack

- **Backend:** Python 3.15+, Django 6.1.4
- **Architecture:** Django MVT (Model-View-Template)
- **Database & ORM:** SQLite (`db.sqlite3`) via Django ORM
- **Frontend:** HTML5, CSS3 (`static/css/style.css`, `static/css/responsive.css`), JavaScript (`static/js/main.js`), Bootstrap 5.3, Bootstrap Icons
- **Environment & Timezone:** `python-dotenv`, `tzdata` (`Asia/Kolkata`, `en-in`)

---

## 4. Project Structure

```text
BCPerioConnect/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
├── .env                    # Local development environment file (excluded from Git)
├── db.sqlite3              # Local SQLite database (excluded from Git)
├── .venv/                  # Local Python virtual environment (excluded from Git)
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── apps/
│   ├── __init__.py
│   ├── core/               # Public pages, ContactInquiryForm, clinic_config, protected dashboard
│   ├── accounts/           # Authentication, registration, UserProfile model, access control
│   ├── treatments/         # Treatment model, form, admin, protected portal view
│   ├── appointments/       # Appointment model, form, admin, protected portal + public request page
│   ├── patients/           # Patient model, form, admin, protected portal view
│   ├── referrals/          # Referral model, form, admin, protected portal view
│   └── staff/              # StaffMember model, form, admin, protected portal view
│
├── templates/
│   ├── base.html           # Shared root HTML & authenticated portal shell
│   ├── components/         # Public navbar, footer, messages
│   ├── includes/           # Authenticated portal sidebar, header, messages
│   ├── public/             # base_public.html + 7 public pages
│   ├── core/               # Protected clinic dashboard
│   ├── accounts/           # login.html, register.html, profile.html
│   ├── appointments/       # index.html (protected) + request.html (public guide)
│   ├── treatments/         # index.html (protected)
│   ├── patients/           # index.html (protected)
│   ├── referrals/          # index.html (protected)
│   ├── staff/              # index.html (protected)
│   └── errors/             # 400, 403, 404, 500 templates
│
├── static/
│   ├── css/
│   │   ├── style.css
│   │   └── responsive.css
│   ├── js/
│   │   └── main.js
│   └── images/
│       ├── logo.svg
│       ├── clinic-hero-placeholder.svg
│       ├── clinic-about-placeholder.svg
│       ├── periodontal-care-placeholder.svg
│       └── dental-implants-placeholder.svg
│
└── media/                  # Local uploaded/approved clinic media (served in DEBUG mode)
```

---

## 5. Prerequisites

- Python 3.12 or higher (tested with Python 3.15.2)
- `pip` package manager
- Windows PowerShell, Command Prompt, or Unix shell

---

## 6. Virtual Environment Setup

Open a terminal in the project folder and create/activate a virtual environment:

**Windows (PowerShell):**

```powershell
cd e:\BrainyBeam_Project\BCPerioConnect
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```cmd
cd e:\BrainyBeam_Project\BCPerioConnect
python -m venv .venv
.venv\Scripts\activate.bat
```

---

## 7. Dependency Installation

With `.venv` activated, install dependencies from `requirements.txt`:

```powershell
pip install -r requirements.txt
```

---

## 8. Environment Configuration

Copy `.env.example` to `.env` for local development (already created locally and excluded from Git by `.gitignore`):

```powershell
Copy-Item .env.example .env
```

Key variables in `.env`:

```env
SECRET_KEY=replace-with-local-development-secret
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

- Never commit `.env` or real production credentials to version control.
- When `DEBUG=False`, Django requires a non-empty `SECRET_KEY` environment variable and raises `ImproperlyConfigured` if omitted.
- Optional public clinic fields (`CLINIC_NAME`, `CLINIC_ADDRESS`, `CLINIC_PHONE`, `CLINIC_EMAIL`, `CLINIC_HOURS_*`) can also be supplied in `.env` or updated in `apps/core/clinic_config.py`.
- Replace placeholder SVGs in `static/images/` with clinic-approved photography and update `APPROVED_IMAGES` in `apps/core/clinic_config.py` once official photos are supplied.

---

## 9. Database Migrations

Verify and apply Django ORM migrations to SQLite (`db.sqlite3`):

```powershell
python manage.py makemigrations
python manage.py migrate
```

---

## 10. Superuser Creation

Create a local administrator account for Django Admin (`/admin/`):

```powershell
python manage.py createsuperuser
```

---

## 11. Server Startup

Start the local development server:

```powershell
python manage.py runserver
```

Open in your browser:
- **Public Clinic Website:** `http://127.0.0.1:8000/`
- **Clinic Management Dashboard (Login Required):** `http://127.0.0.1:8000/dashboard/`
- **Django Admin Panel (Staff/Superuser):** `http://127.0.0.1:8000/admin/`

---

## 12. Available URLs

### Public Website Routes (No Login Required)

| URL | Named Route | Purpose |
| :--- | :--- | :--- |
| `/` | `core:home` | Public Clinic Homepage |
| `/about/` | `core:about` | About the Clinic |
| `/periodontal-services/` | `core:periodontal_services` | Periodontal Services |
| `/dental-implants/` | `core:dental_implants` | Dental Implants Information |
| `/treatment-information/` | `core:treatment_information` | Treatment Information & Preparation |
| `/contact/` | `core:contact` | Contact Details, Hours & Inquiry Form |
| `/patient-information/` | `core:patient_information` | New Patient Information & FAQs |
| `/appointments/request/` | `appointments:request` | Appointment Request Guidance & Portal Links |
| `/accounts/register/` | `accounts:register` | Patient & Clinic Account Registration |
| `/accounts/login/` | `accounts:login` | Clinic User Sign In |

### Protected Clinic Portal & Admin Routes

| URL | Named Route | Access Level |
| :--- | :--- | :--- |
| `/dashboard/` | `core:dashboard` | Authenticated (`@login_required`) |
| `/accounts/` & `/accounts/profile/` | `accounts:profile` | Authenticated (`@login_required`) |
| `/accounts/logout/` | `accounts:logout` | Authenticated (`POST` only) |
| `/patients/` | `patients:index` | Authenticated (`@login_required`) |
| `/appointments/` | `appointments:index` | Authenticated (`@login_required`) |
| `/treatments/` | `treatments:index` | Authenticated (`@login_required`) |
| `/referrals/` | `referrals:index` | Authenticated (`@login_required`) |
| `/staff/` | `staff:index` | Authenticated (`@login_required`) |
| `/admin/` | `admin:index` | Staff / Superusers |

---

## 13. Testing Instructions

Run Django's system checks, migration checks, and full automated test suite:

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py migrate --check
python manage.py test --verbosity=2
```
