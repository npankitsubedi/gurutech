import httpx
from app.config import settings
from app.middleware.error_handler import APIError


async def send_contact_email(name: str, email: str, message: str) -> bool:
    """Send contact form email via Resend (or configured email service)."""
    if not settings.email_api_key:
        raise APIError(502, "Email service not configured")

    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                settings.email_api_url,
                headers={"Authorization": f"Bearer {settings.email_api_key}"},
                json={
                    "from": settings.email_from,
                    "to": settings.contact_email_to,
                    "subject": f"Contact from {name}",
                    "text": f"From: {name} ({email})\n\n{message}",
                },
            )
            if response.status_code != 200:
                raise APIError(502, "Email service error")
            return True
    except httpx.ConnectError:
        raise APIError(502, "Email service unavailable")
