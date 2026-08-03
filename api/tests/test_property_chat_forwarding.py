"""Property-based test: Chat Request Forwarding Preserves Payload.

Property 14: For any chat request containing a message, session_id, and history,
the payload forwarded by the API Gateway to the Chatbot service SHALL contain the
same message, session_id, and history fields with identical values.

**Validates: Requirements 8.4**
"""

import pytest
from unittest.mock import AsyncMock, patch

from hypothesis import given, settings
from hypothesis import strategies as st
from fastapi.testclient import TestClient

from app.main import app


# --- Strategies ---

message_strategy = st.text(min_size=1, max_size=200, alphabet=st.characters(
    whitelist_categories=("L", "N", "P", "Z"),
    min_codepoint=32,
    max_codepoint=126,
))

session_id_strategy = st.text(min_size=1, max_size=50, alphabet=st.characters(
    whitelist_categories=("L", "N"),
    min_codepoint=48,
    max_codepoint=122,
)).filter(lambda s: len(s.strip()) > 0)

history_entry_strategy = st.fixed_dictionaries({
    "role": st.sampled_from(["user", "assistant"]),
    "content": st.text(min_size=1, max_size=200, alphabet=st.characters(
        whitelist_categories=("L", "N", "P", "Z"),
        min_codepoint=32,
        max_codepoint=126,
    )),
})

history_strategy = st.lists(history_entry_strategy, min_size=0, max_size=10)


# --- Property Test ---

@settings(max_examples=50)
@given(
    message=message_strategy,
    session_id=session_id_strategy,
    history=history_strategy,
)
def test_chat_forwarding_preserves_payload(message, session_id, history):
    """Property 14: Chat Request Forwarding Preserves Payload.

    For any valid chat request, the forwarded payload to the Chatbot service
    must contain identical message, session_id, and history values.

    **Validates: Requirements 8.4**
    """
    mock_send = AsyncMock(
        return_value={"response": "OK", "handoff_active": False, "error": False}
    )

    with patch(
        "app.services.chatbot_client.chatbot_client.send_message",
        new=mock_send,
    ):
        client = TestClient(app)
        payload = {
            "message": message,
            "session_id": session_id,
            "history": history,
        }
        response = client.post("/api/v1/chat/", json=payload)

    assert response.status_code == 200, (
        f"Expected 200, got {response.status_code}: {response.text}"
    )

    # Extract the forwarded arguments from the mock call
    mock_send.assert_called_once()
    call_kwargs = mock_send.call_args[1]

    # Assert forwarded payload matches the original request exactly
    assert call_kwargs["message"] == message, (
        f"Message mismatch: sent {message!r}, forwarded {call_kwargs['message']!r}"
    )
    assert call_kwargs["session_id"] == session_id, (
        f"session_id mismatch: sent {session_id!r}, forwarded {call_kwargs['session_id']!r}"
    )
    # History is converted via model_dump() in the router, so compare as list of dicts
    assert call_kwargs["history"] == history, (
        f"History mismatch: sent {history!r}, forwarded {call_kwargs['history']!r}"
    )
