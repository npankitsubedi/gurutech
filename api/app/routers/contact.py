from fastapi import APIRouter
from app.schemas.contact import ContactRequest, ContactResponse
from app.services.email import send_contact_email

router = APIRouter()


@router.post("/", response_model=ContactResponse)
async def submit_contact(data: ContactRequest):
    await send_contact_email(
        name=data.name,
        email=data.email,
        message=data.message,
    )
    return ContactResponse(success=True, message="Message sent successfully")
