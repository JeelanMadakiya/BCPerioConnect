"""Reusable application-level security helpers (rate limiting & log sanitization)."""

import hashlib
import re

from django.core.cache import cache

_CONTROL_CHARS_RE = re.compile(r"[\r\n\t\x00-\x1f\x7f]+")


def sanitize_for_log(value: str, max_length: int = 200) -> str:
    """Strip CR/LF and control characters to prevent log-injection forging."""
    cleaned = _CONTROL_CHARS_RE.sub(" ", str(value or "")).strip()
    return cleaned[:max_length]


def get_client_ip(request) -> str:
    """Return the client IP address safely without blindly trusting spoofed headers."""
    return (request.META.get("REMOTE_ADDR") or "unknown").strip()


def _rate_limit_cache_key(scope: str, identifier: str) -> str:
    digest = hashlib.sha256(f"{scope}:{identifier}".encode("utf-8")).hexdigest()[:32]
    return f"rl:{scope}:{digest}"


def is_rate_limited(scope: str, identifier: str, limit: int) -> bool:
    """Return True if the current attempt count has reached or exceeded the limit."""
    key = _rate_limit_cache_key(scope, identifier)
    return int(cache.get(key, 0)) >= limit


def record_rate_limit_hit(scope: str, identifier: str, window_seconds: int) -> int:
    """Increment and return the rate-limit hit counter for the given window."""
    key = _rate_limit_cache_key(scope, identifier)
    current = cache.get(key)
    if current is None:
        cache.set(key, 1, timeout=window_seconds)
        return 1
    try:
        return cache.incr(key)
    except ValueError:
        cache.set(key, int(current) + 1, timeout=window_seconds)
        return int(current) + 1


def clear_rate_limit(scope: str, identifier: str) -> None:
    """Reset the rate-limit counter after a legitimate action (e.g., valid login)."""
    cache.delete(_rate_limit_cache_key(scope, identifier))
