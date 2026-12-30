"""Security response-header middleware for BCPerioConnect."""

from django.conf import settings

PRIVATE_PATH_PREFIXES = (
    "/dashboard/",
    "/accounts/",
    "/patients/",
    "/appointments/",
    "/treatments/",
    "/referrals/",
    "/staff/",
    "/admin/",
)

PUBLIC_CACHEABLE_EXCEPTIONS = (
    "/appointments/request/",
)


class SecurityHeadersMiddleware:
    """
    Apply defense-in-depth HTTP security headers across all responses:
    - Content-Security-Policy (blocks inline scripts, clickjacking, object embeds)
    - Permissions-Policy (disables unused sensitive browser APIs)
    - Strict Cache-Control: no-store on private clinical/auth pages
    """

    def __init__(self, get_response):
        self.get_response = get_response
        self.csp_policy = getattr(
            settings,
            "CONTENT_SECURITY_POLICY",
            (
                "default-src 'self'; "
                "script-src 'self' https://cdn.jsdelivr.net; "
                "style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; "
                "font-src 'self' https://cdn.jsdelivr.net; "
                "img-src 'self' data:; "
                "connect-src 'self'; "
                "form-action 'self'; "
                "frame-ancestors 'none'; "
                "base-uri 'self'; "
                "object-src 'none'"
            ),
        )
        self.permissions_policy = getattr(
            settings,
            "PERMISSIONS_POLICY",
            "camera=(), microphone=(), geolocation=(), payment=(), usb=()",
        )

    def __call__(self, request):
        response = self.get_response(request)

        response.setdefault("Content-Security-Policy", self.csp_policy)
        response.setdefault("Permissions-Policy", self.permissions_policy)

        path = request.path
        is_private_route = (
            path.startswith(PRIVATE_PATH_PREFIXES)
            and path not in PUBLIC_CACHEABLE_EXCEPTIONS
        )
        if is_private_route or (
            hasattr(request, "user") and request.user.is_authenticated
        ):
            response["Cache-Control"] = (
                "no-store, no-cache, must-revalidate, max-age=0, private"
            )
            response["Pragma"] = "no-cache"

        return response
