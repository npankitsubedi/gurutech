"""Unit tests for the main chat service orchestrator.

Tests the ChatService class which orchestrates:
- RAG query processing (embed → retrieve → confidence check → respond)
- Handoff state management (offer → accept/decline → collect fields → send email)
- Email sending integration with API Gateway

Uses mocking for sentence_transformers and chromadb to avoid heavy dependencies.
"""

import sys
import types
from unittest.mock import MagicMock

# Mock heavy dependencies before importing app modules
_st_mock = types.ModuleType("sentence_transformers")
_st_mock.SentenceTransformer = MagicMock
sys.modules.setdefault("sentence_transformers", _st_mock)

_chromadb_mock = types.ModuleType("chromadb")
_chromadb_mock.Client = MagicMock
_chromadb_config_mock = types.ModuleType("chromadb.config")
_chromadb_config_mock.Settings = MagicMock
sys.modules.setdefault("chromadb", _chromadb_mock)
sys.modules.setdefault("chromadb.config", _chromadb_config_mock)

import pytest

from app.handoff.state import HandoffState, HandoffStateMachine
from app.rag.retriever import RetrievalResult
from app.schemas import ChatMessage, ChatRequest, ChatResponse
from app.service import (
    DECLINE_MESSAGE,
    EMAIL_PROMPT,
    HANDOFF_MESSAGE,
    HANDOFF_PENDING_MESSAGE,
    INVALID_EMAIL_MESSAGE,
    INVALID_PHONE_MESSAGE,
    NAME_PROMPT,
    PHONE_PROMPT,
    ChatService,
)


@pytest.fixture
def mock_retriever():
    """Create a mock retriever that returns configurable results."""
    retriever = MagicMock()
    return retriever


@pytest.fixture
def handoff_machine():
    """Create a fresh HandoffStateMachine."""
    return HandoffStateMachine()


@pytest.fixture
def service(mock_retriever, handoff_machine):
    """Create a ChatService with mocked retriever."""
    return ChatService(retriever=mock_retriever, handoff_machine=handoff_machine)


def make_request(message: str, session_id: str = "test-session", history=None):
    """Helper to create a ChatRequest."""
    return ChatRequest(
        message=message,
        session_id=session_id,
        history=history or [],
    )


class TestRAGQueryFlow:
    """Tests for normal RAG query processing."""

    @pytest.mark.asyncio
    async def test_high_confidence_returns_retrieved_content(self, service, mock_retriever):
        """When confidence >= 0.6, should return the top retrieved document."""
        mock_retriever.retrieve.return_value = RetrievalResult(
            documents=["Guru Technology offers AI solutions.", "More context."],
            metadatas=[{"source": "services"}, {"source": "services"}],
            similarities=[0.85, 0.75],
            confidence=0.80,
        )

        request = make_request("What does Guru do?")
        response = await service.process_message(request)

        assert response.response == "Guru Technology offers AI solutions."
        assert response.handoff_active is False
        assert response.error is False
        mock_retriever.retrieve.assert_called_once_with("What does Guru do?")

    @pytest.mark.asyncio
    async def test_low_confidence_triggers_handoff_offer(self, service, mock_retriever):
        """When confidence < 0.6, should return handoff message."""
        mock_retriever.retrieve.return_value = RetrievalResult(
            documents=["Some vague content."],
            metadatas=[{"source": "general"}],
            similarities=[0.4],
            confidence=0.4,
        )

        request = make_request("What's the weather like?", session_id="s1")
        response = await service.process_message(request)

        assert response.response == HANDOFF_MESSAGE
        assert response.handoff_active is True
        # Verify session is now in OFFERED_HANDOFF state
        assert service.handoff_machine.get_state("s1") == HandoffState.OFFERED_HANDOFF

    @pytest.mark.asyncio
    async def test_empty_retrieval_triggers_handoff(self, service, mock_retriever):
        """When retriever returns empty results (confidence 0.0), should trigger handoff."""
        mock_retriever.retrieve.return_value = RetrievalResult(
            documents=[],
            metadatas=[],
            similarities=[],
            confidence=0.0,
        )

        request = make_request("Random question")
        response = await service.process_message(request)

        assert response.response == HANDOFF_MESSAGE
        assert response.handoff_active is True

    @pytest.mark.asyncio
    async def test_exact_threshold_does_not_trigger_handoff(self, service, mock_retriever):
        """Confidence exactly at 0.6 should NOT trigger handoff."""
        mock_retriever.retrieve.return_value = RetrievalResult(
            documents=["Relevant content here."],
            metadatas=[{"source": "services"}],
            similarities=[0.6],
            confidence=0.6,
        )

        request = make_request("Tell me about services")
        response = await service.process_message(request)

        assert response.response == "Relevant content here."
        assert response.handoff_active is False


class TestHandoffAcceptDecline:
    """Tests for handoff offer acceptance and decline."""

    @pytest.mark.asyncio
    async def test_accept_handoff_starts_name_collection(self, service):
        """Accepting handoff should transition to collecting name."""
        session_id = "s1"
        service.handoff_machine.offer_handoff(session_id, "original question")

        request = make_request("yes", session_id=session_id)
        response = await service.process_message(request)

        assert response.response == NAME_PROMPT
        assert response.handoff_active is True
        assert service.handoff_machine.get_state(session_id) == HandoffState.COLLECTING_NAME

    @pytest.mark.asyncio
    async def test_decline_handoff_returns_to_normal(self, service):
        """Declining handoff should reset session to normal."""
        session_id = "s1"
        service.handoff_machine.offer_handoff(session_id, "original question")

        request = make_request("no", session_id=session_id)
        response = await service.process_message(request)

        assert response.response == DECLINE_MESSAGE
        assert response.handoff_active is False
        assert service.handoff_machine.get_state(session_id) == HandoffState.NORMAL

    @pytest.mark.asyncio
    async def test_ambiguous_response_reprompts(self, service):
        """Ambiguous response to handoff offer should re-prompt."""
        session_id = "s1"
        service.handoff_machine.offer_handoff(session_id, "original question")

        request = make_request("maybe later", session_id=session_id)
        response = await service.process_message(request)

        assert "yes" in response.response.lower() or "no" in response.response.lower()
        assert response.handoff_active is True
        assert service.handoff_machine.get_state(session_id) == HandoffState.OFFERED_HANDOFF

    @pytest.mark.asyncio
    async def test_various_affirmative_keywords(self, service):
        """Various affirmative responses should all be accepted."""
        affirmatives = ["yes", "yeah", "sure", "ok", "please", "y", "absolutely"]

        for word in affirmatives:
            session_id = f"s-{word}"
            service.handoff_machine.offer_handoff(session_id, "question")

            request = make_request(word, session_id=session_id)
            response = await service.process_message(request)

            assert response.response == NAME_PROMPT, f"Failed for '{word}'"


class TestHandoffFieldCollection:
    """Tests for sequential field collection during handoff."""

    @pytest.mark.asyncio
    async def test_valid_name_transitions_to_phone(self, service):
        """Valid name should transition to collecting phone."""
        session_id = "s1"
        service.handoff_machine.offer_handoff(session_id, "question")
        service.handoff_machine.accept_handoff(session_id)

        request = make_request("John Doe", session_id=session_id)
        response = await service.process_message(request)

        assert response.response == PHONE_PROMPT
        assert response.handoff_active is True
        assert service.handoff_machine.get_state(session_id) == HandoffState.COLLECTING_PHONE

    @pytest.mark.asyncio
    async def test_valid_phone_transitions_to_email(self, service):
        """Valid phone should transition to collecting email."""
        session_id = "s1"
        service.handoff_machine.offer_handoff(session_id, "question")
        service.handoff_machine.accept_handoff(session_id)
        service.handoff_machine.set_name(session_id, "John Doe")

        request = make_request("+1-555-123-4567", session_id=session_id)
        response = await service.process_message(request)

        assert response.response == EMAIL_PROMPT
        assert response.handoff_active is True
        assert service.handoff_machine.get_state(session_id) == HandoffState.COLLECTING_EMAIL

    @pytest.mark.asyncio
    async def test_invalid_phone_reprompts(self, service):
        """Invalid phone should ask again with error message."""
        session_id = "s1"
        service.handoff_machine.offer_handoff(session_id, "question")
        service.handoff_machine.accept_handoff(session_id)
        service.handoff_machine.set_name(session_id, "John Doe")

        request = make_request("not a phone number!", session_id=session_id)
        response = await service.process_message(request)

        assert response.response == INVALID_PHONE_MESSAGE
        assert response.handoff_active is True
        assert service.handoff_machine.get_state(session_id) == HandoffState.COLLECTING_PHONE

    @pytest.mark.asyncio
    async def test_invalid_email_reprompts(self, service):
        """Invalid email should ask again with error message."""
        session_id = "s1"
        service.handoff_machine.offer_handoff(session_id, "question")
        service.handoff_machine.accept_handoff(session_id)
        service.handoff_machine.set_name(session_id, "John Doe")
        service.handoff_machine.set_phone(session_id, "+1-555-123-4567")

        request = make_request("not-an-email", session_id=session_id)
        response = await service.process_message(request)

        assert response.response == INVALID_EMAIL_MESSAGE
        assert response.handoff_active is True
        assert service.handoff_machine.get_state(session_id) == HandoffState.COLLECTING_EMAIL


class TestHandoffEmailSending:
    """Tests for creating handoff details for API Gateway delivery."""

    @pytest.mark.asyncio
    async def test_valid_email_returns_handoff_payload(self, service):
        """Valid email should return a handoff payload for the API Gateway."""
        session_id = "s1"
        service.handoff_machine.offer_handoff(session_id, "What is your pricing?")
        service.handoff_machine.accept_handoff(session_id)
        service.handoff_machine.set_name(session_id, "John Doe")
        service.handoff_machine.set_phone(session_id, "+1-555-123-4567")

        request = make_request("john@example.com", session_id=session_id)
        response = await service.process_message(request)

        assert response.response == HANDOFF_PENDING_MESSAGE
        assert response.handoff_active is False
        assert response.error is False
        assert service.handoff_machine.get_state(session_id) == HandoffState.NORMAL
        assert response.handoff_payload.model_dump() == {
            "name": "John Doe",
            "phone": "+1-555-123-4567",
            "email": "john@example.com",
            "original_question": "What is your pricing?",
            "session_id": session_id,
        }


class TestFullHandoffFlow:
    """Integration-style test for the complete handoff flow."""

    @pytest.mark.asyncio
    async def test_complete_handoff_flow(self, service, mock_retriever):
        """Test the full flow: low confidence → offer → accept → collect details."""
        session_id = "full-flow"

        # Step 1: Low confidence query triggers handoff offer
        mock_retriever.retrieve.return_value = RetrievalResult(
            documents=["Irrelevant content"],
            metadatas=[{"source": "test"}],
            similarities=[0.3],
            confidence=0.3,
        )

        response = await service.process_message(
            make_request("What's the meaning of life?", session_id=session_id)
        )
        assert response.response == HANDOFF_MESSAGE
        assert response.handoff_active is True

        # Step 2: User accepts
        response = await service.process_message(
            make_request("yes", session_id=session_id)
        )
        assert response.response == NAME_PROMPT

        # Step 3: Provide name
        response = await service.process_message(
            make_request("Jane Smith", session_id=session_id)
        )
        assert response.response == PHONE_PROMPT

        # Step 4: Provide phone
        response = await service.process_message(
            make_request("+977-1-4444555", session_id=session_id)
        )
        assert response.response == EMAIL_PROMPT

        # Step 5: Provide email and return details to the API Gateway
        response = await service.process_message(
            make_request("jane@smith.com", session_id=session_id)
        )

        assert response.response == HANDOFF_PENDING_MESSAGE
        assert response.handoff_active is False
        assert response.handoff_payload.email == "jane@smith.com"
        assert response.handoff_payload.original_question == "What's the meaning of life?"

        # Session should be back to NORMAL
        assert service.handoff_machine.get_state(session_id) == HandoffState.NORMAL
