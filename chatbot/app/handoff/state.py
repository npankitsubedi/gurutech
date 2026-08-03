"""Handoff state machine for per-session human handoff flow.

Manages the lifecycle of a chatbot session through states:
NORMAL → OFFERED_HANDOFF → COLLECTING_NAME → COLLECTING_PHONE → COLLECTING_EMAIL

Each session tracks collected contact fields (name, phone, email),
the original question that triggered handoff, and a last_activity
timestamp for idle session cleanup.
"""

import time
from enum import Enum
from typing import Optional


class HandoffState(Enum):
    """States in the handoff flow."""

    NORMAL = "normal"
    OFFERED_HANDOFF = "offered_handoff"
    COLLECTING_NAME = "collecting_name"
    COLLECTING_PHONE = "collecting_phone"
    COLLECTING_EMAIL = "collecting_email"


class SessionData:
    """Per-session state tracking for the handoff flow."""

    def __init__(self) -> None:
        self.state: HandoffState = HandoffState.NORMAL
        self.name: Optional[str] = None
        self.phone: Optional[str] = None
        self.email: Optional[str] = None
        self.original_question: Optional[str] = None
        self.last_activity: float = time.time()

    def touch(self) -> None:
        """Update the last_activity timestamp."""
        self.last_activity = time.time()

    def reset(self) -> None:
        """Reset session back to NORMAL state, clearing collected fields."""
        self.state = HandoffState.NORMAL
        self.name = None
        self.phone = None
        self.email = None
        self.original_question = None
        self.touch()


# Session cleanup threshold in seconds (30 minutes)
SESSION_IDLE_TIMEOUT = 30 * 60


class HandoffStateMachine:
    """Manages handoff state for all active sessions.

    Stores per-session state in a dictionary keyed by session_id.
    Provides state transitions and periodic cleanup of idle sessions.
    """

    def __init__(self) -> None:
        self._sessions: dict[str, SessionData] = {}

    def get_session(self, session_id: str) -> SessionData:
        """Get or create session data for the given session_id."""
        if session_id not in self._sessions:
            self._sessions[session_id] = SessionData()
        session = self._sessions[session_id]
        session.touch()
        return session

    def get_state(self, session_id: str) -> HandoffState:
        """Get the current state for a session."""
        return self.get_session(session_id).state

    def is_in_handoff(self, session_id: str) -> bool:
        """Check if session is in any handoff state (not NORMAL)."""
        return self.get_state(session_id) != HandoffState.NORMAL

    def offer_handoff(self, session_id: str, original_question: str) -> None:
        """Transition from NORMAL to OFFERED_HANDOFF.

        Called when confidence score falls below threshold.
        """
        session = self.get_session(session_id)
        if session.state != HandoffState.NORMAL:
            return
        session.state = HandoffState.OFFERED_HANDOFF
        session.original_question = original_question

    def accept_handoff(self, session_id: str) -> None:
        """Transition from OFFERED_HANDOFF to COLLECTING_NAME.

        Called when user agrees to connect with customer service.
        """
        session = self.get_session(session_id)
        if session.state != HandoffState.OFFERED_HANDOFF:
            return
        session.state = HandoffState.COLLECTING_NAME

    def decline_handoff(self, session_id: str) -> None:
        """Transition from OFFERED_HANDOFF back to NORMAL.

        Called when user declines to connect with customer service.
        """
        session = self.get_session(session_id)
        if session.state != HandoffState.OFFERED_HANDOFF:
            return
        session.reset()

    def set_name(self, session_id: str, name: str) -> None:
        """Transition from COLLECTING_NAME to COLLECTING_PHONE.

        Called when a valid name is received.
        """
        session = self.get_session(session_id)
        if session.state != HandoffState.COLLECTING_NAME:
            return
        session.name = name
        session.state = HandoffState.COLLECTING_PHONE

    def set_phone(self, session_id: str, phone: str) -> None:
        """Transition from COLLECTING_PHONE to COLLECTING_EMAIL.

        Called when a valid phone number is received.
        """
        session = self.get_session(session_id)
        if session.state != HandoffState.COLLECTING_PHONE:
            return
        session.phone = phone
        session.state = HandoffState.COLLECTING_EMAIL

    def set_email(self, session_id: str, email: str) -> None:
        """Store validated email. Does NOT auto-transition — caller handles send.

        After this, caller should attempt to send the email and then call
        complete_handoff() or fail_handoff() based on the result.
        """
        session = self.get_session(session_id)
        if session.state != HandoffState.COLLECTING_EMAIL:
            return
        session.email = email

    def get_contact_payload(self, session_id: str) -> Optional[dict]:
        """Get collected contact info if all fields are present.

        Returns dict with name, phone, email, original_question or None.
        """
        session = self.get_session(session_id)
        if session.name and session.phone and session.email and session.original_question:
            return {
                "name": session.name,
                "phone": session.phone,
                "email": session.email,
                "original_question": session.original_question,
                "session_id": session_id,
            }
        return None

    def complete_handoff(self, session_id: str) -> None:
        """Reset session to NORMAL after successful email send."""
        session = self.get_session(session_id)
        session.reset()

    def fail_handoff(self, session_id: str) -> None:
        """Reset session to NORMAL after failed email send."""
        session = self.get_session(session_id)
        session.reset()

    def cleanup_idle_sessions(self) -> int:
        """Remove sessions idle for more than SESSION_IDLE_TIMEOUT seconds.

        Returns the number of sessions removed.
        """
        now = time.time()
        expired_ids = [
            sid
            for sid, session in self._sessions.items()
            if (now - session.last_activity) > SESSION_IDLE_TIMEOUT
        ]
        for sid in expired_ids:
            del self._sessions[sid]
        return len(expired_ids)

    @property
    def active_session_count(self) -> int:
        """Return the number of active sessions."""
        return len(self._sessions)

    def remove_session(self, session_id: str) -> None:
        """Explicitly remove a session from tracking."""
        self._sessions.pop(session_id, None)
