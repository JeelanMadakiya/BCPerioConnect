# BCPerioConnect — Dental Clinic Management System

## 1. Project Overview

**BCPerioConnect** is a modular web-based Dental Clinic Management System built with Python and Django using the Model-View-Template (MVT) architecture.

- **Week 1 Foundation:** Established the 7-app Django architecture, SQLite ORM models, Django Admin branding and model registrations, session authentication, route protection, and internal clinic management dashboard.
- **Week 2 Public Website & Dental Treatment Information:** Added a complete, responsive public-facing dental clinic website (7 public pages + Appointment Request integration foundation), centralized clinic content configuration, validated Django Contact inquiry form with safe local development logging, reusable navigation/footer components, and approved image placeholders.

---

## 2. Project Objectives

- Maintain a clean, modular Django MVT architecture with seven dedicated applications (**Core**, **Accounts**, **Treatments**, **Appointments**, **Patients**, **Referrals**, **Staff**).
- Provide an accessible, responsive public website introducing the clinic, periodontal services, dental implants, treatment categories, patient guidance, and contact inquiries without requiring visitor login.
- Keep all internal clinic management pages (`/dashboard/`, `/patients/`, `/appointments/`, `/treatments/`, `/referrals/`, `/staff/`, `/accounts/`, `/admin/`) protected by Django authentication and permissions.
- Keep clinic details (address, phone, email, hours, treatment text, and approved image paths) centrally configurable without hardcoding across templates.

---

## 3. Technologies Used

- **Backend:** Python 3.15+, Django 6.1.4
- **Architecture:** Django MVT (Model-View-Template)
- **ORM & Database:** Django ORM with SQLite (`db.sqlite3`)
- **Frontend:** HTML5, CSS3 (`style.css`, `responsive.css`), JavaScript (ES6), Bootstrap 5.3, Bootstrap Icons
- **Environment Management:** `python-dotenv` (`.env.example`)
- **Timezone & Localization:** `Asia/Kolkata` (`en-in`), `tzdata`

---

## 4. Project Structure

```text
BCPerioConnect/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
├── db.sqlite3
├── .venv/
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
│   ├── core/               # Public website views/forms/config, protected dashboard, error handlers
│   ├── accounts/           # Auth (login/logout/register/profile), UserProfile model, access control
│   ├── treatments/         # Treatment catalog model, form, admin, protected portal view
│   ├── appointments/       # Appointment model, form, admin, protected portal + public request guide
│   ├── patients/           # Patient record model, form, admin, protected portal view
│   ├── referrals/          # Referral model, form, admin, protected portal view
│   └── staff/              # StaffMember model, form, admin, protected portal view
│
├── templates/
│   ├── base.html           # Shared master HTML & authenticated portal layout
│   ├── components/         # Public navbar, footer, and message alerts
│   ├── includes/           # Portal sidebar, header, and message alerts
│   ├── public/             # base_public.html + 7 public clinic pages
│   ├── core/               # Protected clinic dashboard
│   ├── accounts/           # login.html, register.html, profile.html
│   ├── appointments/       # index.html (protected) + request.html (public integration)
│   ├── treatments/         # index.html (protected)
│   ├── patients/           # index.html (protected)
│   ├── referrals/          # index.html (protected)
│   ├── staff/              # index.html (protected)
│   └── errors/             # Custom 400, 403, 404, 500 templates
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
└── media/                  # Approved clinic uploads / media files (development serving enabled)
```

---

## 5. Configuring Clinic Details & Approved Images

All configurable clinic details are centralized in `apps/core/clinic_config.py` and can also be overridden via `.env` (see `.env.example`):

- `CLINIC_NAME`, `CLINIC_TAGLINE`
- `CLINIC_ADDRESS`, `CLINIC_PHONE`, `CLINIC_EMAIL`
- `CLINIC_HOURS_WEEKDAY`, `CLINIC_HOURS_SATURDAY`, `CLINIC_HOURS_SUNDAY`

### Adding Approved Clinic Photography

No unverified stock photographs are bundled. Clearly marked vector placeholders reside in `static/images/`. To supply approved clinic images:

1. Place approved image files in `static/images/` (or upload/store in `media/`).
2. Update the corresponding paths and captions in `APPROVED_IMAGES` inside `apps/core/clinic_config.py`.

### Local Contact Form Handling

Outbound SMTP email delivery is not configured for local development. Valid submissions to `/contact/` are validated with Django forms and CSRF protection, logged cleanly to the local server logger, and acknowledged honestly without falsely claiming that an external email was dispatched.

---

## 6. Setup & Installation

```powershell
cd e:\BrainyBeam_Project\BCPerioConnect
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
```

---

## 7. Running Locally

```powershell
python manage.py runserver
```

- **Public Clinic Website:** `http://127.0.0.1:8000/`
- **Clinic Portal Dashboard (Login Required):** `http://127.0.0.1:8000/dashboard/`
- **Django Admin Panel (Staff/Superuser):** `http://127.0.0.1:8000/admin/`

---

## 8. Available URLs

### Public Clinic Website (No Login Required)

| URL Path | View Name | Description |
| :--- | :--- | :--- |
| `/` | `core:home` | Public clinic homepage |
| `/about/` | `core:about` | About the Clinic |
| `/periodontal-services/` | `core:periodontal_services` | Periodontal Services overview & clinic catalog |
| `/dental-implants/` | `core:dental_implants` | Dental Implants patient education |
| `/treatment-information/` | `core:treatment_information` | Treatment categories & visit preparation |
| `/contact/` | `core:contact` | Clinic contact details, hours & validated inquiry form |
| `/patient-information/` | `core:patient_information` | New patient guide, preparation & FAQs |
| `/appointments/request/` | `appointments:request` | Public appointment request guidance & portal links |
| `/accounts/register/` | `accounts:register` | Patient & clinic account registration |
| `/accounts/login/` | `accounts:login` | Clinic sign-in page |

### Protected Clinic Management Portal (`@login_required` / Staff Admin)

| URL Path | View Name | Access Level |
| :--- | :--- | :--- |
| `/dashboard/` | `core:dashboard` | Authenticated users |
| `/accounts/` & `/accounts/profile/` | `accounts:profile` | Authenticated users |
| `/accounts/logout/` | `accounts:logout` | Authenticated users (`POST` only) |
| `/patients/` | `patients:index` | Authenticated users |
| `/appointments/` | `appointments:index` | Authenticated users |
| `/treatments/` | `treatments:index` | Authenticated users |
| `/referrals/` | `referrals:index` | Authenticated users |
| `/staff/` | `staff:index` | Authenticated users |
| `/admin/` | `admin:index` | Staff / Superusers |

---

## 9. Verification & Testing Commands

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py migrate --check
python manage.py test --verbosity=2
```
