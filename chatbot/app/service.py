"""Main chat service orchestrator.

Orchestrates the full chat flow:
1. Check if session is in handoff state → handle handoff field collection
2. If not in handoff: embed query → retrieve top-k → check confidence
3. If confidence < threshold: offer handoff, respond with handoff message
4. If confidence >= threshold: build prompt with chunks + history → return response

Integrates handoff email sending via httpx to API Gateway /api/v1/contact/handoff.
Uses lazy-loaded embedding model (load on first request, not at startup).
Single-request processing only — no concurrent embedding calls.

Requirements: 6.1, 6.2, 6.3, 7.1, 7.6, 7.7, 7.8
"""

import logging

import httpx

from app.config import settings
from app.handoff.state import HandoffState, HandoffStateMachine
from app.handoff.validator import validate_email, validate_phone
from app.rag.prompt import build_prompt
from app.rag.retriever import Retriever
from app.schemas import ChatRequest, ChatResponse, HandoffPayload

logger = logging.getLogger(__name__)

# The handoff offer message (per requirement 7.1)
HANDOFF_MESSAGE = (
    "I am incompetent to answer that, but I can connect you to the "
    "customer service people at Guru. Would you like me to do that?"
)

# Prompts for collecting contact fields during handoff
NAME_PROMPT = "Sure, I'd be happy to connect you. Could you please provide your name?"
PHONE_PROMPT = "Thanks! Now, could you please provide your phone number?"
EMAIL_PROMPT = "Great! Finally, could you please provide your email address?"

# Responses after handoff completion
HANDOFF_SUCCESS_MESSAGE = (
    "Your information has been forwarded to the customer service team. "
    "They will reach out to you soon!"
)
HANDOFF_FAILURE_MESSAGE = (
    "I'm sorry, but I was unable to forward your information at this time. "
    "Please try contacting Guru Technology directly via the website contact form."
)

# Decline response
DECLINE_MESSAGE = (
    "No problem! Feel free to ask me anything else about Guru Technology."
)

# Validation error messages
INVALID_EMAIL_MESSAGE = (
    "That doesn't appear to be a valid email address. "
    "Please provide a valid email (e.g., name@example.com)."
)
INVALID_PHONE_MESSAGE = (
    "That doesn't appear to be a valid phone number. "
    "Please provide a phone number using only digits, spaces, hyphens, "
    "parentheses, or a leading + sign."
)
INVALID_NAME_MESSAGE = "Please provide a valid name (at least 1 character)."


class ChatService:
    """Main orchestrator for the chatbot service.

    Manages the full lifecycle of a chat interaction including
    RAG retrieval, confidence checking, and human handoff flow.

    Uses lazy initialization for the retriever (which lazy-loads
    the embedding model on first use).
    """

    def __init__(
        self,
        retriever: Retriever | None = None,
        handoff_machine: HandoffStateMachine | None = None,
    ):
        """Initialize the chat service.

        Args:
            retriever: Optional Retriever instance (created lazily if not provided).
            handoff_machine: Optional HandoffStateMachine (created if not provided).
        """
        self._retriever: Retriever | None = retriever
        self._handoff_machine = handoff_machine or HandoffStateMachine()

    @property
    def retriever(self) -> Retriever:
        """Lazy-load the retriever (and thus the embedding model) on first use."""
        if self._retriever is None:
            self._retriever = Retriever()
        return self._retriever

    @property
    def handoff_machine(self) -> HandoffStateMachine:
        """Access the handoff state machine."""
        return self._handoff_machine

    async def process_message(self, request: ChatRequest) -> ChatResponse:
        """Process a chat message and return a response.

        This is the main entry point for handling user messages.
        It checks the session handoff state first, then falls through
        to normal RAG processing if the session is in NORMAL state.

        Args:
            request: The incoming chat request with message, session_id, history.

        Returns:
            ChatResponse with the assistant's response text.
        """
        session_id = request.session_id
        message = request.message.strip()

        # Periodically clean up idle sessions
        self._handoff_machine.cleanup_idle_sessions()

        # Step 1: Check if session is in a handoff state
        if self._handoff_machine.is_in_handoff(session_id):
            return await self._handle_handoff(session_id, message)

        # Step 2: Normal RAG flow — embed, retrieve, check confidence
        return await self._handle_rag_query(request)

    async def _handle_rag_query(self, request: ChatRequest) -> ChatResponse:
        """Handle a normal RAG query: embed → retrieve → confidence check → respond.

        Args:
            request: The incoming chat request.

        Returns:
            ChatResponse with either the RAG-generated answer or handoff offer.
        """
        session_id = request.session_id
        message = request.message.strip()

        # Retrieve relevant chunks
        result = self.retriever.retrieve(message)

        # Check confidence against threshold
        if result.confidence < settings.confidence_threshold:
            # Low confidence — offer handoff
            self._handoff_machine.offer_handoff(session_id, message)
            return ChatResponse(response=HANDOFF_MESSAGE, handoff_active=True)

        # Confidence is sufficient — build prompt and return response
        prompt = build_prompt(
            chunks=result.documents,
            history=request.history,
            user_query=message,
        )

        # For now, return the retrieved context as the response since no LLM API
        # is configured. The prompt is built but we return a synthesized response
        # based on the retrieved documents.
        response_text = self._synthesize_response(result.documents)

        return ChatResponse(response=response_text, handoff_active=False)

    def _synthesize_response(self, documents: list[str]) -> str:
        """Synthesize a response from retrieved documents.

        Since no LLM API is configured yet, this returns the most relevant
        retrieved content directly. In production, this would be replaced
        by an LLM call using the constructed prompt.

        Args:
            documents: Retrieved document chunks ordered by relevance.

        Returns:
            A synthesized response string.
        """
        if not documents:
            return "I don't have enough information to answer that question."

        # Return the top chunk as the response (most relevant)
        # In production, the LLM would generate a proper answer from all chunks
        return documents[0]

    async def _handle_handoff(self, session_id: str, message: str) -> ChatResponse:
        """Handle messages when session is in a handoff state.

        Routes to the appropriate handler based on the current handoff state.

        Args:
            session_id: The session identifier.
            message: The user's message.

        Returns:
            ChatResponse appropriate for the current handoff state.
        """
        state = self._handoff_machine.get_state(session_id)

        if state == HandoffState.OFFERED_HANDOFF:
            return await self._handle_offered_handoff(session_id, message)
        elif state == HandoffState.COLLECTING_NAME:
            return await self._handle_collecting_name(session_id, message)
        elif state == HandoffState.COLLECTING_PHONE:
            return await self._handle_collecting_phone(session_id, message)
        elif state == HandoffState.COLLECTING_EMAIL:
            return await self._handle_collecting_email(session_id, message)
        else:
            # Should not happen, but reset to normal just in case
            self._handoff_machine.complete_handoff(session_id)
            return ChatResponse(response=DECLINE_MESSAGE)

    async def _handle_offered_handoff(
        self, session_id: str, message: str
    ) -> ChatResponse:
        """Handle user response to handoff offer (accept or decline).

        Detects acceptance/decline from the user's message.

        Args:
            session_id: The session identifier.
            message: The user's message (expected yes/no type response).

        Returns:
            ChatResponse — either starts field collection or declines.
        """
        if self._is_acceptance(message):
            self._handoff_machine.accept_handoff(session_id)
            return ChatResponse(response=NAME_PROMPT, handoff_active=True)
        elif self._is_decline(message):
            self._handoff_machine.decline_handoff(session_id)
            return ChatResponse(response=DECLINE_MESSAGE, handoff_active=False)
        else:
            # Ambiguous response — re-offer
            return ChatResponse(
                response="I wasn't sure about that. Would you like me to connect "
                "you to customer service? Please reply with 'yes' or 'no'.",
                handoff_active=True,
            )

    async def _handle_collecting_name(
        self, session_id: str, message: str
    ) -> ChatResponse:
        """Handle name collection during handoff.

        Args:
            session_id: The session identifier.
            message: The user's message (expected to be their name).

        Returns:
            ChatResponse — asks for phone if valid, re-prompts if invalid.
        """
        name = message.strip()
        if not name or len(name) < 1:
            return ChatResponse(response=INVALID_NAME_MESSAGE, handoff_active=True)

        self._handoff_machine.set_name(session_id, name)
        return ChatResponse(response=PHONE_PROMPT, handoff_active=True)

    async def _handle_collecting_phone(
        self, session_id: str, message: str
    ) -> ChatResponse:
        """Handle phone collection during handoff.

        Args:
            session_id: The session identifier.
            message: The user's message (expected to be their phone number).

        Returns:
            ChatResponse — asks for email if valid, re-prompts if invalid.
        """
        phone = message.strip()
        if not validate_phone(phone):
            return ChatResponse(response=INVALID_PHONE_MESSAGE, handoff_active=True)

        self._handoff_machine.set_phone(session_id, phone)
        return ChatResponse(response=EMAIL_PROMPT, handoff_active=True)

    async def _handle_collecting_email(
        self, session_id: str, message: str
    ) -> ChatResponse:
        """Handle email collection during handoff, then send to API Gateway.

        Args:
            session_id: The session identifier.
            message: The user's message (expected to be their email).

        Returns:
            ChatResponse — confirms success or reports failure.
        """
        email = message.strip()
        if not validate_email(email):
            return ChatResponse(response=INVALID_EMAIL_MESSAGE, handoff_active=True)

        # Store the email
        self._handoff_machine.set_email(session_id, email)

        # Get the complete contact payload
        payload = self._handoff_machine.get_contact_payload(session_id)
        if payload is None:
            # Should not happen if state machine is working correctly
            logger.error(
                "Failed to get contact payload for session %s", session_id
            )
            self._handoff_machine.fail_handoff(session_id)
            return ChatResponse(
                response=HANDOFF_FAILURE_MESSAGE, handoff_active=False, error=True
            )

        # Send the handoff email via API Gateway
        success = await self._send_handoff_email(payload)

        if success:
            self._handoff_machine.complete_handoff(session_id)
            return ChatResponse(
                response=HANDOFF_SUCCESS_MESSAGE, handoff_active=False
            )
        else:
            self._handoff_machine.fail_handoff(session_id)
            return ChatResponse(
                response=HANDOFF_FAILURE_MESSAGE, handoff_active=False, error=True
            )

    async def _send_handoff_email(self, payload: dict) -> bool:
        """Send handoff contact information to the API Gateway.

        POSTs the HandoffPayload to /api/v1/contact/handoff on the API Gateway.

        Args:
            payload: Dictionary with name, phone, email, original_question, session_id.

        Returns:
            True if the email was sent successfully, False otherwise.
        """
        url = f"{settings.api_gateway_url.rstrip('/')}/api/v1/contact/handoff"

        try:
            # Validate payload structure
            handoff_payload = HandoffPayload(**payload)

            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(
                    url,
                    json=handoff_payload.model_dump(),
                )

            if response.status_code == 200:
                logger.info(
                    "Handoff email sent successfully for session %s",
                    payload.get("session_id"),
                )
                return True
            else:
                logger.error(
                    "Handoff email failed with status %d: %s",
                    response.status_code,
                    response.text,
                )
                return False

        except httpx.TimeoutException:
            logger.error("Timeout sending handoff email to API Gateway")
            return False
        except httpx.ConnectError:
            logger.error("Could not connect to API Gateway at %s", url)
            return False
        except Exception as e:
            logger.error("Unexpected error sending handoff email: %s", str(e))
            return False

    @staticmethod
    def _is_acceptance(message: str) -> bool:
        """Detect if a message indicates acceptance of the handoff offer.

        Args:
            message: The user's message text.

        Returns:
            True if the message indicates acceptance.
        """
        affirmative_keywords = {
            "yes", "yeah", "yep", "sure", "ok", "okay", "please",
            "yea", "y", "absolutely", "definitely", "go ahead",
            "connect me", "yes please", "do it",
        }
        normalized = message.lower().strip()
        return normalized in affirmative_keywords

    @staticmethod
    def _is_decline(message: str) -> bool:
        """Detect if a message indicates decline of the handoff offer.

        Args:
            message: The user's message text.

        Returns:
            True if the message indicates decline.
        """
        negative_keywords = {
            "no", "nope", "nah", "no thanks", "n", "never",
            "not now", "no thank you", "decline",
        }
        normalized = message.lower().strip()
        return normalized in negative_keywords
