from fastapi import APIRouter
from app.schemas.contact import ContactRequest, ContactResponse, HandoffPayload
from app.services.email import send_contact_form_email, send_handoff_email

router = APIRouter()


@router.post("/", response_model=ContactResponse)
async def submit_contact(data: ContactRequest):
    """Handle contact form submission — sends email via SMTP to customer service."""
    send_contact_form_email(
        name=data.name,
        email=data.email,
        subject=data.subject,
        message=data.message,
    )
    return ContactResponse(success=True, message="Message sent successfully")


@router.post("/handoff", response_model=ContactResponse)
async def submit_handoff(data: HandoffPayload):
    """Handle chatbot handoff — sends visitor contact info via SMTP to customer service."""
    send_handoff_email(
        name=data.name,
        phone=data.phone,
        email=data.email,
        original_question=data.original_question,
    )
    return ContactResponse(success=True, message="Handoff information sent successfully")
