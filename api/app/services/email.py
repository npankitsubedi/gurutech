import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from app.config import settings
from app.middleware.error_handler import APIError


def send_email(to: str, subject: str, body: str) -> None:
    """Send an email via the configured SMTP server.

    Raises APIError(500) if the email cannot be sent.
    """
    if (
        not settings.smtp_host
        or not settings.smtp_from_address
        or not settings.smtp_customer_service_email
    ):
        raise APIError(500, "SMTP service not configured")

    msg = MIMEMultipart()
    msg["From"] = settings.smtp_from_address
    msg["To"] = to
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP(settings.smtp_host, settings.smtp_port) as server:
            server.starttls()
            server.login(settings.smtp_username, settings.smtp_password)
            server.send_message(msg)
    except (smtplib.SMTPException, OSError) as e:
        raise APIError(500, "Failed to send email")


def send_contact_form_email(
    name: str, email: str, subject: str, message: str
) -> None:
    """Send a contact form submission email to customer service."""
    body = (
        f"New contact form submission:\n\n"
        f"Name: {name}\n"
        f"Email: {email}\n"
        f"Subject: {subject}\n\n"
        f"Message:\n{message}"
    )
    send_email(
        to=settings.smtp_customer_service_email,
        subject=f"Contact Form: {subject}",
        body=body,
    )


def send_handoff_email(
    name: str, phone: str, email: str, original_question: str
) -> None:
    """Send a chatbot handoff notification email to customer service."""
    body = (
        f"Chatbot handoff request:\n\n"
        f"Name: {name}\n"
        f"Phone: {phone}\n"
        f"Email: {email}\n\n"
        f"Original Question:\n{original_question}"
    )
    send_email(
        to=settings.smtp_customer_service_email,
        subject=f"Chatbot Handoff: {name}",
        body=body,
    )
