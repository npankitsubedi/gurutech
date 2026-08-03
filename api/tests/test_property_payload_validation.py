"""Property-based test for payload validation rejection.

**Property 3: Payload Validation Rejection**
**Validates: Requirements 3.7**

For any request payload that violates the API Gateway's Pydantic schema constraints
(missing required fields, invalid types, constraint violations), the API SHALL return
a 422 Unprocessable Entity response without forwarding the request to any internal service.
"""

from unittest.mock import patch, AsyncMock

import pytest
from fastapi.testclient import TestClient
from hypothesis import given, settings, assume
from hypothesis import strategies as st

from app.main import app


client = TestClient(app)


# --- Strategies for invalid chat payloads ---

@st.composite
def chat_missing_message(draw):
    """Chat payload missing the required 'message' field."""
    payload = {
        "session_id": draw(st.text(min_size=1, max_size=50)),
        "history": [],
    }
    return payload


@st.composite
def chat_empty_message(draw):
    """Chat payload with an empty message (violates min_length=1)."""
    payload = {
        "message": "",
        "session_id": draw(st.text(min_size=1, max_size=50)),
        "history": [],
    }
    return payload


@st.composite
def chat_message_too_long(draw):
    """Chat payload with message exceeding 2000 chars."""
    length = draw(st.integers(min_value=2001, max_value=3000))
    payload = {
        "message": "x" * length,
        "session_id": draw(st.text(min_size=1, max_size=50)),
        "history": [],
    }
    return payload


@st.composite
def chat_missing_session_id(draw):
    """Chat payload missing the required 'session_id' field."""
    payload = {
        "message": draw(st.text(min_size=1, max_size=100)),
        "history": [],
    }
    return payload


@st.composite
def chat_invalid_history_item(draw):
    """Chat payload with invalid history entry (bad role or missing content)."""
    invalid_history = [
        {"role": draw(st.sampled_from(["admin", "system", "bot", ""])), "content": "hello"}
    ]
    payload = {
        "message": draw(st.text(min_size=1, max_size=100)),
        "session_id": draw(st.text(min_size=1, max_size=50)),
        "history": invalid_history,
    }
    return payload


# Combine all invalid chat strategies
invalid_chat_payload = st.one_of(
    chat_missing_message(),
    chat_empty_message(),
    chat_message_too_long(),
    chat_missing_session_id(),
    chat_invalid_history_item(),
)


# --- Strategies for invalid contact payloads ---

@st.composite
def contact_missing_email(draw):
    """Contact payload missing the required 'email' field."""
    payload = {
        "name": draw(st.text(min_size=1, max_size=50)),
        "subject": draw(st.text(min_size=1, max_size=100)),
        "message": draw(st.text(min_size=1, max_size=200)),
    }
    return payload


@st.composite
def contact_invalid_email(draw):
    """Contact payload with invalid email format."""
    # Generate strings that are clearly not valid emails
    invalid_email = draw(st.sampled_from([
        "notanemail",
        "missing@",
        "@nodomain",
        "spaces in@email.com",
        "no-at-sign.com",
        "",
        "user@@double.com",
        "user@.com",
    ]))
    payload = {
        "name": draw(st.text(min_size=1, max_size=50)),
        "email": invalid_email,
        "subject": draw(st.text(min_size=1, max_size=100)),
        "message": draw(st.text(min_size=1, max_size=200)),
    }
    return payload


@st.composite
def contact_missing_name(draw):
    """Contact payload missing the required 'name' field."""
    payload = {
        "email": "valid@example.com",
        "subject": draw(st.text(min_size=1, max_size=100)),
        "message": draw(st.text(min_size=1, max_size=200)),
    }
    return payload


@st.composite
def contact_missing_subject(draw):
    """Contact payload missing the required 'subject' field."""
    payload = {
        "name": draw(st.text(min_size=1, max_size=50)),
        "email": "valid@example.com",
        "message": draw(st.text(min_size=1, max_size=200)),
    }
    return payload


@st.composite
def contact_empty_name(draw):
    """Contact payload with empty name (violates min_length=1)."""
    payload = {
        "name": "",
        "email": "valid@example.com",
        "subject": draw(st.text(min_size=1, max_size=100)),
        "message": draw(st.text(min_size=1, max_size=200)),
    }
    return payload


@st.composite
def contact_message_too_long(draw):
    """Contact payload with message exceeding 5000 chars."""
    length = draw(st.integers(min_value=5001, max_value=6000))
    payload = {
        "name": draw(st.text(min_size=1, max_size=50)),
        "email": "valid@example.com",
        "subject": draw(st.text(min_size=1, max_size=100)),
        "message": "x" * length,
    }
    return payload


# Combine all invalid contact strategies
invalid_contact_payload = st.one_of(
    contact_missing_email(),
    contact_invalid_email(),
    contact_missing_name(),
    contact_missing_subject(),
    contact_empty_name(),
    contact_message_too_long(),
)


# --- Property Tests ---


@settings(max_examples=50)
@given(payload=invalid_chat_payload)
def test_invalid_chat_payload_returns_422_without_forwarding(payload):
    """Property 3: Invalid chat payloads return 422 without forwarding to Chatbot.

    **Validates: Requirements 3.7**
    """
    with patch(
        "app.services.chatbot_client.ChatbotClient.send_message",
        new_callable=AsyncMock,
    ) as mock_send:
        response = client.post("/api/v1/chat/", json=payload)

        assert response.status_code == 422, (
            f"Expected 422 for invalid payload {payload}, got {response.status_code}"
        )
        # Verify the request was NOT forwarded to the chatbot service
        mock_send.assert_not_called()


@settings(max_examples=50)
@given(payload=invalid_contact_payload)
def test_invalid_contact_payload_returns_422_without_forwarding(payload):
    """Property 3: Invalid contact payloads return 422 without forwarding/sending email.

    **Validates: Requirements 3.7**
    """
    with patch(
        "app.services.email.send_contact_form_email",
    ) as mock_email:
        response = client.post("/api/v1/contact/", json=payload)

        assert response.status_code == 422, (
            f"Expected 422 for invalid payload {payload}, got {response.status_code}"
        )
        # Verify the request was NOT forwarded to the email service
        mock_email.assert_not_called()
