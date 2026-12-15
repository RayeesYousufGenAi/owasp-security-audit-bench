"""OWASP Top 10 static checks for SSRF URL validation, weak hashes, and open redirects."""

from __future__ import annotations

import ipaddress
from urllib.parse import urlparse


def is_safe_outbound_url(url: str) -> tuple[bool, str]:
    parsed = urlparse(url.strip())
    if parsed.scheme != "https":
        return False, "Only HTTPS scheme is allowed"
    host = parsed.hostname or ""
    if not host or host in {"localhost", "127.0.0.1", "::1"}:
        return False, "Loopback host blocked (SSRF)"
    try:
        ip = ipaddress.ip_address(host)
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved:
            return False, "Private/internal IP blocked (SSRF)"
    except ValueError:
        pass
    return True, "ok"
