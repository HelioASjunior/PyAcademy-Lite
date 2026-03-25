from __future__ import annotations

from flask import current_app


def build_security_headers() -> dict[str, str]:
    script_src = ["'self'", "'unsafe-inline'", "https://cdnjs.cloudflare.com"]
    connect_src = ["'self'"]
    frame_src = ["'none'"]
    img_src = ["'self'", "data:"]
    style_src = ["'self'", "'unsafe-inline'", "https://cdnjs.cloudflare.com", "https://fonts.googleapis.com"]
    font_src = ["'self'", "data:", "https://fonts.gstatic.com", "https://cdnjs.cloudflare.com"]

    if current_app.config.get("CAPTCHA_ENABLED", False):
        provider = str(current_app.config.get("CAPTCHA_PROVIDER", "turnstile")).lower()
        if provider == "turnstile":
            script_src.append("https://challenges.cloudflare.com")
            connect_src.append("https://challenges.cloudflare.com")
            frame_src = ["https://challenges.cloudflare.com"]
        elif provider == "recaptcha":
            script_src.extend(["https://www.google.com", "https://www.gstatic.com"])
            connect_src.extend(["https://www.google.com", "https://www.gstatic.com"])
            frame_src = ["https://www.google.com", "https://www.gstatic.com"]

    csp = (
        "default-src 'self'; "
        f"img-src {' '.join(img_src)}; "
        f"style-src {' '.join(style_src)}; "
        f"script-src {' '.join(script_src)}; "
        f"font-src {' '.join(font_src)}; "
        f"connect-src {' '.join(connect_src)}; "
        f"frame-src {' '.join(frame_src)}; "
        "frame-ancestors 'none'; "
        "base-uri 'self'; "
        "form-action 'self'"
    )
    return {
        "Content-Security-Policy": csp,
        "X-Content-Type-Options": "nosniff",
        "X-Frame-Options": "DENY",
        "Referrer-Policy": "strict-origin-when-cross-origin",
        "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
    }


def is_production() -> bool:
    return bool(current_app.config.get("ENVIRONMENT") == "production")
