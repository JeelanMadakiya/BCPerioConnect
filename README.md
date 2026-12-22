# BCPerioConnect — Clinic Management System

## 1. Project Overview

**BCPerioConnect** is a modular web-based Clinic Management System built with Python and Django using the Model-View-Template (MVT) architecture. Designed for periodontal and specialty dental clinics, this Week 1 initialization establishes the core Django project architecture, authentication and access control foundation, SQLite database integration, Django Admin portal, responsive healthcare dashboard interface, and seven modular clinic applications.

---

## 2. Project Objectives

- Establish a clean, maintainable, modular Django project structure suitable for incremental expansion.
- Configure seven dedicated Django applications: **Core**, **Accounts**, **Treatments**, **Appointments**, **Patients**, **Referrals**, and **Staff**.
- Implement secure session-based authentication (sign in, sign out, registration foundation, profile management, and route protection).
- Configure foundational Django ORM models, forms, views, URLs, and Django Admin registrations for every clinic module.
- Provide a modern, responsive, clinical UI built with Bootstrap 5, custom CSS, and reusable Django templates.
- Verify application quality through automated Django tests, live HTTP checks, and multi-viewport responsive testing.

---

## 3. Technologies Used

- **Backend:** Python 3.15+, Django 6.1.4
- **Architecture:** Django MVT (Model-View-Template)
- **ORM & Database:** Django ORM with SQLite (`db.sqlite3`)
- **Frontend:** HTML5, CSS3, JavaScript (ES6), Bootstrap 5.3, Bootstrap Icons
- **Environment Management:** `python-dotenv` (`.env.example` template)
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
├── db.sqlite3                  # Created locally after running migrations (excluded from Git)
├── .venv/                      # Local virtual environment (excluded from Git)
│
├── config/
│   ├── __init__.py
│   ├── settings.py             # Modular Django configuration & environment support
│   ├── urls.py                 # Root URL router using include() + custom error handlers
│   ├── asgi.py
│   └── wsgi.py
│
├── apps/
│   ├── __init__.py
│   ├── core/                   # Main dashboard, shared base model, context processor, error views
│   ├── accounts/               # Authentication, registration, UserProfile model, access control
│   ├── treatments/             # Treatments foundation (Treatment model, form, admin, view)
│   ├── appointments/           # Appointments foundation (Appointment model, form, admin, view)
│   ├── patients/               # Patients foundation (Patient model, form, admin, view)
│   ├── referrals/              # Referrals foundation (Referral model, form, admin, view)
│   └── staff/                  # Staff foundation (StaffMember model, form, admin, view)
│
├── templates/
│   ├── base.html               # Master clinical dashboard layout
│   ├── includes/               # Reusable sidebar, header, and message alerts
│   ├── core/
│   │   └── dashboard.html
│   ├── accounts/               # login.html, register.html, profile.html
│   ├── treatments/
│   │   └── index.html
│   ├── appointments/
│   │   └── index.html
│   ├── patients/
│   │   └── index.html
│   ├── referrals/
│   │   └── index.html
│   ├── staff/
│   │   └── index.html
│   └── errors/                 # Custom 400, 403, 404, 500 error templates
│
├── static/
│   ├── css/
│   │   └── style.css           # Clinical UI theme & responsive drawer rules
│   ├── js/
│   │   └── main.js             # Mobile/tablet sidebar toggle behavior
│   └── images/
│       └── logo.svg            # BCPerioConnect emblem
│
└── media/                      # User-uploaded media directory (dev serving enabled)
```

---

## 5. Prerequisites

- Python 3.12 or higher installed on your machine
- `pip` package manager
- PowerShell, Command Prompt, or bash terminal

---

## 6. Installation Instructions

Navigate to the project directory:

```powershell
cd e:\BrainyBeam_Project\BCPerioConnect
```

Optionally create a local `.env` file from `.env.example` to customize environment settings:

```powershell
Copy-Item .env.example .env
```

> Never commit your `.env` file or real secret keys to version control.

---

## 7. Virtual Environment Setup

Create and activate a local Python virtual environment:

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## 8. Dependency Installation

With the virtual environment activated, install the required packages:

```powershell
pip install -r requirements.txt
```

---

## 9. Database Migration Commands

Apply all database migrations to initialize `db.sqlite3`:

```powershell
python manage.py makemigrations
python manage.py migrate
```

Verify Django system configuration:

```powershell
python manage.py check
```

---

## 10. Superuser Creation

Create an administrator account to access `/admin/` and manage clinic records:

```powershell
python manage.py createsuperuser
```

Follow the prompts to enter a username, email address, and secure password. A linked `UserProfile` with the `Clinic Administrator` role is automatically created via Django signals.

---

## 11. Development Server Startup

Start the local Django development server:

```powershell
python manage.py runserver
```

Then open your browser and visit:

- Application Dashboard: `http://127.0.0.1:8000/`
- Django Administration Panel: `http://127.0.0.1:8000/admin/`

---

## 12. Available URLs

| URL Path | Module | Access Level | Description |
| :--- | :--- | :--- | :--- |
| `/` | Core | Public / Enhanced when signed in | Main clinic dashboard, module cards, quick access, system info |
| `/accounts/` | Accounts | Authenticated (`@login_required`) | Account overview and profile management |
| `/accounts/profile/` | Accounts | Authenticated (`@login_required`) | User & clinic profile details update form |
| `/accounts/login/` | Accounts | Public | Clinic user sign-in page |
| `/accounts/logout/` | Accounts | Authenticated (`POST` only) | Secure session sign-out |
| `/accounts/register/` | Accounts | Public | New clinic account registration foundation |
| `/treatments/` | Treatments | Authenticated (`@login_required`) | Treatments catalog foundation landing page |
| `/appointments/` | Appointments | Authenticated (`@login_required`) | Appointments scheduling foundation landing page |
| `/patients/` | Patients | Authenticated (`@login_required`) | Patient records foundation landing page |
| `/referrals/` | Referrals | Authenticated (`@login_required`) | Patient referrals foundation landing page |
| `/staff/` | Staff | Authenticated (`@login_required`) | Clinic staff directory foundation landing page |
| `/admin/` | Admin | Staff / Superuser | Django Administration panel with registered clinic models |

---

## 13. Testing Instructions

Run the full automated Django test suite across all seven applications:

```powershell
python manage.py test --verbosity=2
```

Run tests for an individual module (example):

```powershell
python manage.py test apps.accounts --verbosity=2
```

The test suite verifies:
- Project settings, SQLite database configuration, localization (`Asia/Kolkata`, `en-in`), and installed apps.
- Dashboard rendering and navigation across all seven modules.
- Authentication flows (valid login, invalid credentials, POST-only logout, registration validation, profile updates).
- CSRF protection enforcement and form validation error handling.
- Route protection for anonymous users and Django Admin access control for non-staff users.
- Foundational ORM models, relational integrity, forms, and Django Admin registrations across all applications.
