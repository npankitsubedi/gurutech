"""Property-based test for handoff sequential field collection.

Property 12: Handoff Sequential Field Collection
Validates: Requirements 7.3

For any session in handoff state with N fields already collected (where N < 3),
the chatbot's next response SHALL prompt for field N+1 in the sequence:
name → phone → email.
"""

from hypothesis import given, settings, HealthCheck
from hypothesis import strategies as st

from app.handoff.state import HandoffState, HandoffStateMachine


# Strategies for generating valid field values
session_ids = st.text(min_size=1, max_size=50, alphabet=st.characters(whitelist_categories=("L", "N")))
names = st.text(min_size=1, max_size=100, alphabet=st.characters(whitelist_categories=("L", "N", "Zs")))
phones = st.from_regex(r"\+?[\d\s\-\(\)]{5,20}", fullmatch=True)
emails = st.emails()
questions = st.text(min_size=1, max_size=200, alphabet=st.characters(whitelist_categories=("L", "N", "Zs", "P")))


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(session_id=session_ids, question=questions)
def test_accept_handoff_transitions_to_collecting_name(session_id: str, question: str):
    """**Validates: Requirements 7.3**

    After offer_handoff + accept_handoff, the state SHALL be COLLECTING_NAME,
    which is the first field in the sequence (field 0 → name).
    """
    sm = HandoffStateMachine()
    sm.offer_handoff(session_id, question)
    sm.accept_handoff(session_id)

    state = sm.get_state(session_id)
    assert state == HandoffState.COLLECTING_NAME, (
        f"After accepting handoff, expected COLLECTING_NAME but got {state}. "
        f"Session: {session_id}"
    )


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(session_id=session_ids, question=questions, name=names)
def test_set_name_transitions_to_collecting_phone(session_id: str, question: str, name: str):
    """**Validates: Requirements 7.3**

    After collecting name (field 0), the state SHALL transition to
    COLLECTING_PHONE (field 1), maintaining the sequential order.
    """
    sm = HandoffStateMachine()
    sm.offer_handoff(session_id, question)
    sm.accept_handoff(session_id)
    sm.set_name(session_id, name)

    state = sm.get_state(session_id)
    assert state == HandoffState.COLLECTING_PHONE, (
        f"After set_name, expected COLLECTING_PHONE but got {state}. "
        f"Session: {session_id}, Name: {name}"
    )


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(session_id=session_ids, question=questions, name=names, phone=phones)
def test_set_phone_transitions_to_collecting_email(
    session_id: str, question: str, name: str, phone: str
):
    """**Validates: Requirements 7.3**

    After collecting phone (field 1), the state SHALL transition to
    COLLECTING_EMAIL (field 2), maintaining the sequential order.
    """
    sm = HandoffStateMachine()
    sm.offer_handoff(session_id, question)
    sm.accept_handoff(session_id)
    sm.set_name(session_id, name)
    sm.set_phone(session_id, phone)

    state = sm.get_state(session_id)
    assert state == HandoffState.COLLECTING_EMAIL, (
        f"After set_phone, expected COLLECTING_EMAIL but got {state}. "
        f"Session: {session_id}, Phone: {phone}"
    )


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(session_id=session_ids, question=questions, name=names, phone=phones)
def test_out_of_order_set_phone_is_noop_during_name_collection(
    session_id: str, question: str, name: str, phone: str
):
    """**Validates: Requirements 7.3**

    Fields can only be collected in the correct order. Calling set_phone
    while in COLLECTING_NAME state SHALL be a no-op (state unchanged).
    """
    sm = HandoffStateMachine()
    sm.offer_handoff(session_id, question)
    sm.accept_handoff(session_id)

    # Try to set phone before name — should be a no-op
    sm.set_phone(session_id, phone)

    state = sm.get_state(session_id)
    assert state == HandoffState.COLLECTING_NAME, (
        f"Out-of-order set_phone should be no-op, expected COLLECTING_NAME but got {state}. "
        f"Session: {session_id}"
    )

    # Verify phone was not stored
    session = sm.get_session(session_id)
    assert session.phone is None, (
        f"Phone should not be stored when out of order, but got: {session.phone}"
    )


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(session_id=session_ids, question=questions, email=emails)
def test_out_of_order_set_email_is_noop_during_name_collection(
    session_id: str, question: str, email: str
):
    """**Validates: Requirements 7.3**

    Fields can only be collected in the correct order. Calling set_email
    while in COLLECTING_NAME state SHALL be a no-op (state unchanged).
    """
    sm = HandoffStateMachine()
    sm.offer_handoff(session_id, question)
    sm.accept_handoff(session_id)

    # Try to set email before name — should be a no-op
    sm.set_email(session_id, email)

    state = sm.get_state(session_id)
    assert state == HandoffState.COLLECTING_NAME, (
        f"Out-of-order set_email should be no-op, expected COLLECTING_NAME but got {state}. "
        f"Session: {session_id}"
    )

    # Verify email was not stored
    session = sm.get_session(session_id)
    assert session.email is None, (
        f"Email should not be stored when out of order, but got: {session.email}"
    )


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(session_id=session_ids, question=questions, name=names, email=emails)
def test_out_of_order_set_email_is_noop_during_phone_collection(
    session_id: str, question: str, name: str, email: str
):
    """**Validates: Requirements 7.3**

    Fields can only be collected in the correct order. Calling set_email
    while in COLLECTING_PHONE state SHALL be a no-op (state unchanged).
    """
    sm = HandoffStateMachine()
    sm.offer_handoff(session_id, question)
    sm.accept_handoff(session_id)
    sm.set_name(session_id, name)

    # Try to set email before phone — should be a no-op
    sm.set_email(session_id, email)

    state = sm.get_state(session_id)
    assert state == HandoffState.COLLECTING_PHONE, (
        f"Out-of-order set_email should be no-op, expected COLLECTING_PHONE but got {state}. "
        f"Session: {session_id}"
    )

    # Verify email was not stored
    session = sm.get_session(session_id)
    assert session.email is None, (
        f"Email should not be stored when out of order, but got: {session.email}"
    )
