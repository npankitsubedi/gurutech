"""Unit tests for the handoff state machine."""

import time
from unittest.mock import patch

import pytest

from app.handoff.state import (
    HandoffState,
    HandoffStateMachine,
    SessionData,
    SESSION_IDLE_TIMEOUT,
)


class TestSessionData:
    """Tests for SessionData initialization and methods."""

    def test_initial_state_is_normal(self):
        session = SessionData()
        assert session.state == HandoffState.NORMAL

    def test_initial_fields_are_none(self):
        session = SessionData()
        assert session.name is None
        assert session.phone is None
        assert session.email is None
        assert session.original_question is None

    def test_touch_updates_last_activity(self):
        session = SessionData()
        original_time = session.last_activity
        time.sleep(0.01)
        session.touch()
        assert session.last_activity > original_time

    def test_reset_clears_all_fields(self):
        session = SessionData()
        session.state = HandoffState.COLLECTING_EMAIL
        session.name = "John"
        session.phone = "1234567890"
        session.email = "john@example.com"
        session.original_question = "What services do you offer?"

        session.reset()

        assert session.state == HandoffState.NORMAL
        assert session.name is None
        assert session.phone is None
        assert session.email is None
        assert session.original_question is None


class TestHandoffStateMachine:
    """Tests for the HandoffStateMachine class."""

    def setup_method(self):
        self.sm = HandoffStateMachine()

    def test_get_session_creates_new_session(self):
        session = self.sm.get_session("sess-1")
        assert session.state == HandoffState.NORMAL
        assert self.sm.active_session_count == 1

    def test_get_session_returns_existing_session(self):
        session1 = self.sm.get_session("sess-1")
        session1.name = "Alice"
        session2 = self.sm.get_session("sess-1")
        assert session2.name == "Alice"
        assert self.sm.active_session_count == 1

    def test_get_state_returns_current_state(self):
        assert self.sm.get_state("sess-1") == HandoffState.NORMAL

    def test_is_in_handoff_false_for_normal(self):
        assert self.sm.is_in_handoff("sess-1") is False

    def test_is_in_handoff_true_for_offered(self):
        self.sm.offer_handoff("sess-1", "test question")
        assert self.sm.is_in_handoff("sess-1") is True

    def test_is_in_handoff_true_for_collecting(self):
        self.sm.offer_handoff("sess-1", "test question")
        self.sm.accept_handoff("sess-1")
        assert self.sm.is_in_handoff("sess-1") is True


class TestStateTransitions:
    """Tests for state transition methods."""

    def setup_method(self):
        self.sm = HandoffStateMachine()
        self.session_id = "test-session"

    def test_offer_handoff_transitions_from_normal(self):
        self.sm.offer_handoff(self.session_id, "What is AI?")
        assert self.sm.get_state(self.session_id) == HandoffState.OFFERED_HANDOFF
        session = self.sm.get_session(self.session_id)
        assert session.original_question == "What is AI?"

    def test_offer_handoff_no_op_if_not_normal(self):
        self.sm.offer_handoff(self.session_id, "Q1")
        self.sm.accept_handoff(self.session_id)
        # Now in COLLECTING_NAME, offer_handoff should be a no-op
        self.sm.offer_handoff(self.session_id, "Q2")
        assert self.sm.get_state(self.session_id) == HandoffState.COLLECTING_NAME

    def test_accept_handoff_transitions_to_collecting_name(self):
        self.sm.offer_handoff(self.session_id, "What is AI?")
        self.sm.accept_handoff(self.session_id)
        assert self.sm.get_state(self.session_id) == HandoffState.COLLECTING_NAME

    def test_accept_handoff_no_op_if_not_offered(self):
        self.sm.accept_handoff(self.session_id)
        assert self.sm.get_state(self.session_id) == HandoffState.NORMAL

    def test_decline_handoff_returns_to_normal(self):
        self.sm.offer_handoff(self.session_id, "What is AI?")
        self.sm.decline_handoff(self.session_id)
        assert self.sm.get_state(self.session_id) == HandoffState.NORMAL
        session = self.sm.get_session(self.session_id)
        assert session.original_question is None

    def test_decline_handoff_no_op_if_not_offered(self):
        self.sm.offer_handoff(self.session_id, "Q1")
        self.sm.accept_handoff(self.session_id)
        # Now in COLLECTING_NAME, decline should not work
        self.sm.decline_handoff(self.session_id)
        assert self.sm.get_state(self.session_id) == HandoffState.COLLECTING_NAME

    def test_set_name_transitions_to_collecting_phone(self):
        self.sm.offer_handoff(self.session_id, "Q1")
        self.sm.accept_handoff(self.session_id)
        self.sm.set_name(self.session_id, "Alice")
        assert self.sm.get_state(self.session_id) == HandoffState.COLLECTING_PHONE
        session = self.sm.get_session(self.session_id)
        assert session.name == "Alice"

    def test_set_name_no_op_if_not_collecting_name(self):
        self.sm.set_name(self.session_id, "Alice")
        assert self.sm.get_state(self.session_id) == HandoffState.NORMAL

    def test_set_phone_transitions_to_collecting_email(self):
        self.sm.offer_handoff(self.session_id, "Q1")
        self.sm.accept_handoff(self.session_id)
        self.sm.set_name(self.session_id, "Alice")
        self.sm.set_phone(self.session_id, "+1-555-0123")
        assert self.sm.get_state(self.session_id) == HandoffState.COLLECTING_EMAIL
        session = self.sm.get_session(self.session_id)
        assert session.phone == "+1-555-0123"

    def test_set_phone_no_op_if_not_collecting_phone(self):
        self.sm.offer_handoff(self.session_id, "Q1")
        self.sm.accept_handoff(self.session_id)
        # Still COLLECTING_NAME
        self.sm.set_phone(self.session_id, "1234567890")
        assert self.sm.get_state(self.session_id) == HandoffState.COLLECTING_NAME

    def test_set_email_stores_email(self):
        self.sm.offer_handoff(self.session_id, "Q1")
        self.sm.accept_handoff(self.session_id)
        self.sm.set_name(self.session_id, "Alice")
        self.sm.set_phone(self.session_id, "1234567890")
        self.sm.set_email(self.session_id, "alice@example.com")
        session = self.sm.get_session(self.session_id)
        assert session.email == "alice@example.com"
        # State remains COLLECTING_EMAIL until complete_handoff is called
        assert session.state == HandoffState.COLLECTING_EMAIL

    def test_set_email_no_op_if_not_collecting_email(self):
        self.sm.offer_handoff(self.session_id, "Q1")
        self.sm.accept_handoff(self.session_id)
        self.sm.set_email(self.session_id, "alice@example.com")
        session = self.sm.get_session(self.session_id)
        assert session.email is None


class TestFullHandoffFlow:
    """Test the complete handoff flow from start to finish."""

    def setup_method(self):
        self.sm = HandoffStateMachine()
        self.session_id = "flow-session"

    def test_complete_flow_success(self):
        # Start in NORMAL
        assert self.sm.get_state(self.session_id) == HandoffState.NORMAL

        # Low confidence triggers handoff offer
        self.sm.offer_handoff(self.session_id, "How much does your AI service cost?")
        assert self.sm.get_state(self.session_id) == HandoffState.OFFERED_HANDOFF

        # User accepts
        self.sm.accept_handoff(self.session_id)
        assert self.sm.get_state(self.session_id) == HandoffState.COLLECTING_NAME

        # Provide name
        self.sm.set_name(self.session_id, "Bob Smith")
        assert self.sm.get_state(self.session_id) == HandoffState.COLLECTING_PHONE

        # Provide phone
        self.sm.set_phone(self.session_id, "+977-1-4567890")
        assert self.sm.get_state(self.session_id) == HandoffState.COLLECTING_EMAIL

        # Provide email
        self.sm.set_email(self.session_id, "bob@company.com")

        # Get payload
        payload = self.sm.get_contact_payload(self.session_id)
        assert payload is not None
        assert payload["name"] == "Bob Smith"
        assert payload["phone"] == "+977-1-4567890"
        assert payload["email"] == "bob@company.com"
        assert payload["original_question"] == "How much does your AI service cost?"
        assert payload["session_id"] == self.session_id

        # Complete the handoff
        self.sm.complete_handoff(self.session_id)
        assert self.sm.get_state(self.session_id) == HandoffState.NORMAL

    def test_flow_with_decline(self):
        self.sm.offer_handoff(self.session_id, "What is your pricing?")
        assert self.sm.get_state(self.session_id) == HandoffState.OFFERED_HANDOFF

        self.sm.decline_handoff(self.session_id)
        assert self.sm.get_state(self.session_id) == HandoffState.NORMAL

    def test_flow_with_email_failure(self):
        self.sm.offer_handoff(self.session_id, "Question")
        self.sm.accept_handoff(self.session_id)
        self.sm.set_name(self.session_id, "Alice")
        self.sm.set_phone(self.session_id, "555-0123")
        self.sm.set_email(self.session_id, "alice@test.com")

        # Email send fails
        self.sm.fail_handoff(self.session_id)
        assert self.sm.get_state(self.session_id) == HandoffState.NORMAL


class TestContactPayload:
    """Tests for get_contact_payload."""

    def setup_method(self):
        self.sm = HandoffStateMachine()
        self.session_id = "payload-session"

    def test_returns_none_when_fields_incomplete(self):
        self.sm.offer_handoff(self.session_id, "Q1")
        self.sm.accept_handoff(self.session_id)
        self.sm.set_name(self.session_id, "Alice")
        # phone and email not set
        assert self.sm.get_contact_payload(self.session_id) is None

    def test_returns_none_for_new_session(self):
        assert self.sm.get_contact_payload(self.session_id) is None

    def test_returns_payload_when_all_fields_set(self):
        self.sm.offer_handoff(self.session_id, "Q1")
        self.sm.accept_handoff(self.session_id)
        self.sm.set_name(self.session_id, "Alice")
        self.sm.set_phone(self.session_id, "123")
        self.sm.set_email(self.session_id, "a@b.com")
        payload = self.sm.get_contact_payload(self.session_id)
        assert payload is not None
        assert payload["name"] == "Alice"
        assert payload["phone"] == "123"
        assert payload["email"] == "a@b.com"
        assert payload["original_question"] == "Q1"


class TestSessionCleanup:
    """Tests for idle session cleanup."""

    def setup_method(self):
        self.sm = HandoffStateMachine()

    def test_cleanup_removes_idle_sessions(self):
        # Create a session
        self.sm.get_session("old-session")
        assert self.sm.active_session_count == 1

        # Manually set last_activity to past the timeout
        session = self.sm.get_session("old-session")
        session.last_activity = time.time() - SESSION_IDLE_TIMEOUT - 1

        removed = self.sm.cleanup_idle_sessions()
        assert removed == 1
        assert self.sm.active_session_count == 0

    def test_cleanup_keeps_active_sessions(self):
        self.sm.get_session("active-session")
        removed = self.sm.cleanup_idle_sessions()
        assert removed == 0
        assert self.sm.active_session_count == 1

    def test_cleanup_mixed_sessions(self):
        # Create active and idle sessions
        self.sm.get_session("active-1")
        self.sm.get_session("active-2")
        self.sm.get_session("idle-1")
        self.sm.get_session("idle-2")

        # Make idle sessions expire
        self.sm._sessions["idle-1"].last_activity = time.time() - SESSION_IDLE_TIMEOUT - 1
        self.sm._sessions["idle-2"].last_activity = time.time() - SESSION_IDLE_TIMEOUT - 100

        removed = self.sm.cleanup_idle_sessions()
        assert removed == 2
        assert self.sm.active_session_count == 2
        assert "active-1" in self.sm._sessions
        assert "active-2" in self.sm._sessions

    def test_remove_session_explicit(self):
        self.sm.get_session("sess-1")
        self.sm.get_session("sess-2")
        self.sm.remove_session("sess-1")
        assert self.sm.active_session_count == 1
        assert "sess-1" not in self.sm._sessions

    def test_remove_nonexistent_session_no_error(self):
        self.sm.remove_session("does-not-exist")
        assert self.sm.active_session_count == 0


class TestMultipleSessions:
    """Tests for multiple concurrent sessions."""

    def setup_method(self):
        self.sm = HandoffStateMachine()

    def test_independent_session_states(self):
        self.sm.offer_handoff("sess-1", "Q1")
        self.sm.get_session("sess-2")  # stays NORMAL

        assert self.sm.get_state("sess-1") == HandoffState.OFFERED_HANDOFF
        assert self.sm.get_state("sess-2") == HandoffState.NORMAL

    def test_sessions_dont_interfere(self):
        # Progress sess-1 through the flow
        self.sm.offer_handoff("sess-1", "Q1")
        self.sm.accept_handoff("sess-1")
        self.sm.set_name("sess-1", "Alice")

        # Progress sess-2 independently
        self.sm.offer_handoff("sess-2", "Q2")
        self.sm.decline_handoff("sess-2")

        # Verify independence
        assert self.sm.get_state("sess-1") == HandoffState.COLLECTING_PHONE
        assert self.sm.get_state("sess-2") == HandoffState.NORMAL
        assert self.sm.get_session("sess-1").name == "Alice"
        assert self.sm.get_session("sess-2").name is None
