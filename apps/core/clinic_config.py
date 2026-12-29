"""
Centralized, configurable public clinic information for BCPerioConnect.

Avoids hardcoding clinic details across templates. Real clinic contact details,
hours, and approved image paths can be supplied via environment variables or
updated here in one place without inventing unverified medical claims or data.
"""

import os


def _env_or_placeholder(env_key: str, placeholder: str) -> tuple[str, bool]:
    value = os.getenv(env_key, "").strip()
    if value:
        return value, False
    return placeholder, True


def get_clinic_profile() -> dict:
    """Return configurable clinic identity, contact placeholders, and hours."""
    name = os.getenv("CLINIC_NAME", "BCPerioConnect").strip() or "BCPerioConnect"
    tagline = (
        os.getenv(
            "CLINIC_TAGLINE",
            "Periodontal Care & Dental Implant Specialty Clinic",
        ).strip()
        or "Periodontal Care & Dental Implant Specialty Clinic"
    )
    address, address_placeholder = _env_or_placeholder(
        "CLINIC_ADDRESS",
        "[Clinic Street Address, City, PIN — To Be Supplied by Clinic]",
    )
    phone, phone_placeholder = _env_or_placeholder(
        "CLINIC_PHONE",
        "[Clinic Contact Number — To Be Supplied]",
    )
    email, email_placeholder = _env_or_placeholder(
        "CLINIC_EMAIL",
        "[Clinic Contact Email — To Be Supplied]",
    )
    weekday_hours, weekday_placeholder = _env_or_placeholder(
        "CLINIC_HOURS_WEEKDAY",
        "[Monday – Friday: Opening Hours To Be Supplied]",
    )
    saturday_hours, saturday_placeholder = _env_or_placeholder(
        "CLINIC_HOURS_SATURDAY",
        "[Saturday: Opening Hours To Be Supplied]",
    )
    sunday_hours, sunday_placeholder = _env_or_placeholder(
        "CLINIC_HOURS_SUNDAY",
        "[Sunday: Closed / Hours To Be Supplied]",
    )

    return {
        "name": name,
        "tagline": tagline,
        "short_intro": (
            "BCPerioConnect provides dedicated periodontal care, dental implant "
            "information, and structured patient guidance in a calm, clinical setting."
        ),
        "address": address,
        "phone": phone,
        "email": email,
        "opening_hours": [
            {"days": "Monday – Friday", "hours": weekday_hours},
            {"days": "Saturday", "hours": saturday_hours},
            {"days": "Sunday", "hours": sunday_hours},
        ],
        "has_placeholder_details": any(
            [
                address_placeholder,
                phone_placeholder,
                email_placeholder,
                weekday_placeholder,
                saturday_placeholder,
                sunday_placeholder,
            ]
        ),
        "email_delivery_configured": False,
    }


APPROVED_IMAGES = {
    "hero_clinic": {
        "static_path": "images/clinic-hero-placeholder.svg",
        "alt": "BCPerioConnect clinical reception and periodontal consultation placeholder graphic",
        "caption": "Image placeholder — Replace with approved clinic photography in static/images/ or media/",
        "is_placeholder": True,
    },
    "about_clinic": {
        "static_path": "images/clinic-about-placeholder.svg",
        "alt": "BCPerioConnect dental treatment suite and sterilization area placeholder graphic",
        "caption": "Image placeholder — Replace with approved clinic facility photograph",
        "is_placeholder": True,
    },
    "periodontal_care": {
        "static_path": "images/periodontal-care-placeholder.svg",
        "alt": "Periodontal gum health and evaluation educational illustration placeholder",
        "caption": "Educational illustration placeholder — Replace with clinic-approved periodontal imagery",
        "is_placeholder": True,
    },
    "dental_implants": {
        "static_path": "images/dental-implants-placeholder.svg",
        "alt": "Dental implant structure educational illustration placeholder",
        "caption": "Educational illustration placeholder — Replace with clinic-approved implant imagery",
        "is_placeholder": True,
    },
}


PUBLIC_NAV_ITEMS = [
    {"key": "home", "label": "Home", "url_name": "core:home"},
    {"key": "about", "label": "About Clinic", "url_name": "core:about"},
    {
        "key": "periodontal_services",
        "label": "Periodontal Services",
        "url_name": "core:periodontal_services",
    },
    {
        "key": "dental_implants",
        "label": "Dental Implants",
        "url_name": "core:dental_implants",
    },
    {
        "key": "treatment_information",
        "label": "Treatment Information",
        "url_name": "core:treatment_information",
    },
    {
        "key": "patient_information",
        "label": "Patient Information",
        "url_name": "core:patient_information",
    },
    {"key": "contact", "label": "Contact", "url_name": "core:contact"},
]


WHY_CHOOSE_ITEMS = [
    {
        "icon": "bi-clipboard2-heart",
        "title": "Focused Periodontal Care",
        "description": (
            "Structured care pathways dedicated to gum health, periodontal maintenance, "
            "and restorative implant planning."
        ),
    },
    {
        "icon": "bi-chat-square-text",
        "title": "Clear Patient Communication",
        "description": (
            "Plain-language explanations of consultations, diagnostic evaluations, "
            "and next steps before any treatment begins."
        ),
    },
    {
        "icon": "bi-shield-check",
        "title": "Organized Clinical Records",
        "description": (
            "Integrated digital patient, appointment, treatment, and referral coordination "
            "supporting continuity of care."
        ),
    },
    {
        "icon": "bi-people",
        "title": "Collaborative Referral Support",
        "description": (
            "Designed to work alongside referring general dentists and patients throughout "
            "evaluation and follow-up visits."
        ),
    },
]


ABOUT_CLINIC_CONTENT = {
    "overview": (
        "BCPerioConnect is a specialty dental clinic platform centered on periodontal "
        "health, supportive maintenance, and dental implant care. This section is ready "
        "for the clinic's official background summary once supplied."
    ),
    "mission": (
        "To deliver attentive, transparent periodontal and dental implant care while "
        "helping patients make informed decisions about their oral health."
    ),
    "approach": [
        {
            "title": "Thorough Diagnostic Assessment",
            "text": (
                "Care begins with a review of medical and dental history alongside a "
                "focused clinical examination tailored to each patient's needs."
            ),
        },
        {
            "title": "Individualized Treatment Planning",
            "text": (
                "Treatment options, stages, and home-care guidance are discussed clearly "
                "with the patient prior to scheduling procedures."
            ),
        },
        {
            "title": "Ongoing Periodontal Maintenance",
            "text": (
                "Long-term gum and implant health relies on coordinated follow-up visits "
                "and consistent preventive hygiene."
            ),
        },
    ],
    "supplied_placeholders": [
        {
            "label": "Clinic History & Founding Background",
            "note": "[To be supplied by clinic — official establishment background and clinic story.]",
        },
        {
            "label": "Clinical Team & Credentials",
            "note": "[To be supplied by clinic — verified specialist names, degrees, and registrations.]",
        },
        {
            "label": "Clinic Facilities & Equipment",
            "note": "[To be supplied by clinic — approved list of diagnostic imaging, operatories, and sterilization facilities.]",
        },
    ],
}


PERIODONTAL_SERVICES_CATALOG = [
    {
        "code_label": "Diagnostic & Evaluation",
        "title": "Comprehensive Periodontal Examination",
        "summary": (
            "A focused clinical assessment of gum tissues, pocket measurements, and "
            "supporting structures to understand current periodontal health."
        ),
        "guidance": (
            "General educational overview. Specific diagnostic steps and imaging "
            "recommendations are determined during an in-person consultation."
        ),
    },
    {
        "code_label": "Non-Surgical Care",
        "title": "Scaling and Root Planing",
        "summary": (
            "Deep professional cleaning beneath the gumline to remove plaque and "
            "calculus deposits and support healthier gum attachment."
        ),
        "guidance": (
            "General educational overview. The clinician advises whether non-surgical "
            "therapy is appropriate based on clinical findings."
        ),
    },
    {
        "code_label": "Surgical Care",
        "title": "Periodontal Surgical Procedures",
        "summary": (
            "Specialized procedures considered when deeper periodontal pockets or "
            "gum recession require direct clinical attention beyond routine cleaning."
        ),
        "guidance": (
            "Clinic-specific surgical protocols and post-operative instructions will "
            "be supplied directly by the treating clinician."
        ),
    },
    {
        "code_label": "Supportive Therapy",
        "title": "Periodontal Maintenance Visits",
        "summary": (
            "Scheduled follow-up hygiene and monitoring appointments designed to help "
            "maintain gum stability after initial periodontal care."
        ),
        "guidance": (
            "Visit frequency is individualized according to each patient's clinical "
            "history and ongoing oral hygiene needs."
        ),
    },
]


DENTAL_IMPLANT_CONTENT = {
    "educational_notice": (
        "The overview below provides general patient education about dental implants. "
        "Suitability, clinical protocols, timelines, and fees vary by individual case "
        "and are confirmed only after an in-person clinical evaluation."
    ),
    "what_are_implants": (
        "A dental implant is a small biocompatible fixture placed into the jawbone to "
        "act as an artificial root supporting a replacement tooth, bridge, or denture. "
        "It is designed to integrate with surrounding bone tissue over a healing period "
        "before the final restoration is attached."
    ),
    "process_steps": [
        {
            "step": "01",
            "title": "Consultation & Clinical Assessment",
            "detail": (
                "General evaluation of oral health, gum condition, medical history, and "
                "bone structure to assess whether implant treatment is an appropriate option."
            ),
        },
        {
            "step": "02",
            "title": "Individualized Treatment Planning",
            "detail": (
                "Discussion of restorative options, expected stages, and coordination "
                "with your general or restorative dentist where applicable."
            ),
        },
        {
            "step": "03",
            "title": "Implant Placement & Healing Phase",
            "detail": (
                "Placement of the implant fixture followed by a clinician-monitored "
                "healing period so the surrounding bone can stabilize around the implant."
            ),
        },
        {
            "step": "04",
            "title": "Final Restoration & Long-Term Maintenance",
            "detail": (
                "Attachment of the custom prosthetic tooth or restoration, followed by "
                "regular home hygiene and professional periodontal maintenance visits."
            ),
        },
    ],
    "general_benefits": [
        "Supports replacement teeth without relying on neighboring natural teeth for anchorage.",
        "Helps restore comfortable chewing function and natural appearance.",
        "Designed to work alongside routine brushing, flossing, and regular dental checkups.",
        "Can be planned for single-tooth replacement or multi-tooth restorative support.",
    ],
    "patient_considerations": [
        "Healthy gum tissue and adequate jawbone support are reviewed before implant planning.",
        "Overall medical history, medications, and habits such as tobacco use are discussed during consultation.",
        "Clinic-specific fee schedules, implant systems, and written consent details are provided directly by the clinic — no pricing or clinical guarantees are published online.",
    ],
}


TREATMENT_INFORMATION_CATEGORIES = [
    {
        "category_key": "diagnostic",
        "title": "Diagnostic & Periodontal Evaluation",
        "overview": (
            "Initial consultations and examinations focused on assessing gum health, "
            "identifying periodontal concerns, and outlining care options."
        ),
        "preparation": (
            "Bring a list of current medications, relevant dental records or referral "
            "notes if available, and any questions you wish to discuss."
        ),
    },
    {
        "category_key": "preventive",
        "title": "Preventive & Non-Surgical Periodontal Care",
        "overview": (
            "Foundational gum therapies and professional hygiene care aimed at "
            "reducing plaque buildup and supporting healthy gum tissue."
        ),
        "preparation": (
            "Continue normal brushing and flossing prior to your visit unless your "
            "clinician advises specific preparation instructions."
        ),
    },
    {
        "category_key": "surgical",
        "title": "Periodontal Surgical Care",
        "overview": (
            "Specialized periodontal procedures discussed when clinical findings "
            "indicate care beyond non-surgical therapy."
        ),
        "preparation": (
            "Clinic-specific pre-procedure and recovery instructions are provided "
            "in writing by the clinic prior to any scheduled procedure."
        ),
    },
    {
        "category_key": "implantology",
        "title": "Dental Implantology",
        "overview": (
            "Consultation, planning, placement, and supportive maintenance related "
            "to tooth replacement with dental implants."
        ),
        "preparation": (
            "Implant treatment protocols and staging are determined individually "
            "following clinical evaluation."
        ),
    },
    {
        "category_key": "maintenance",
        "title": "Periodontal Maintenance & Follow-Up",
        "overview": (
            "Ongoing supportive care visits designed to monitor gum and implant "
            "stability over time."
        ),
        "preparation": (
            "Inform the clinic of any changes in your medical history, medications, "
            "or oral comfort at each maintenance visit."
        ),
    },
]


PATIENT_INFO_CONTENT = {
    "welcome": (
        "Whether you are visiting for an initial periodontal consultation, a referral "
        "from your dentist, or ongoing maintenance, our goal is to make your visit clear "
        "and well organized."
    ),
    "visit_preparation": [
        "Arrive 10–15 minutes ahead of your scheduled appointment time for check-in.",
        "Bring a current list of medications, allergies, and relevant medical conditions.",
        "Carry any referral letter or recent dental radiographs provided by your dentist, if available.",
        "Write down any symptoms or questions you would like to review with the clinician.",
        "Do not submit sensitive medical history or personal health records through public contact forms; medical details are reviewed securely with the clinic.",
    ],
    "appointment_guidance": [
        "New patients may create a clinic portal account using the Patient Registration page.",
        "To request a consultation or follow-up visit, use the Appointment Request page or contact the clinic directly once official contact details are published.",
        "Appointment dates and times are confirmed by clinic staff—submitting an inquiry does not automatically book an appointment slot.",
    ],
    "faqs": [
        {
            "question": "Do I need a dentist's referral to visit the clinic?",
            "answer": (
                "Patients often visit either through a referral from their general dentist "
                "or by contacting the clinic directly for a consultation. Clinic-specific "
                "referral policies will be confirmed by the reception team."
            ),
        },
        {
            "question": "What happens during a first periodontal consultation?",
            "answer": (
                "A first visit generally includes reviewing your medical and dental history, "
                "examining your gums and supporting tissues, and discussing findings and "
                "potential next steps. Exact procedures vary by individual need."
            ),
        },
        {
            "question": "How do I register or request an appointment?",
            "answer": (
                "You can register a user account via the Patient Registration page and "
                "review appointment request options through our Appointment Request page. "
                "Clinic staff confirm all appointment timings directly."
            ),
        },
        {
            "question": "Should I include medical details in the public Contact form?",
            "answer": (
                "No. Please keep public contact messages to general inquiries only and "
                "avoid sharing sensitive personal medical information online."
            ),
        },
    ],
}
