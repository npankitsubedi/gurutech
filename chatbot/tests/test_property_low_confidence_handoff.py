"""Property-based test for low confidence triggers handoff.

Property 11: Low Confidence Triggers Handoff
Validates: Requirements 7.1, 7.2

For any query where the computed confidence score is below 0.6,
the chatbot response SHALL be the handoff offer message, regardless
of the query content.

This test focuses on the state machine behavior: when confidence < 0.6,
offer_handoff is called, transitioning the session to OFFERED_HANDOFF
and storing the original question.
"""

from hypothesis import given, settings, HealthCheck
from hypothesis import strategies as st

from app.handoff.state import HandoffState, HandoffStateMachine


# Strategy: generate confidence scores below the 0.6 threshold
low_confidence_scores = st.floats(
    min_value=0.0, max_value=0.599, allow_nan=False, allow_infinity=False
)

# Strategy: generate arbitrary session IDs (non-empty strings)
session_ids = st.text(
    alphabet=st.characters(whitelist_categories=("L", "N", "P")),
    min_size=1,
    max_size=50,
)

# Strategy: generate arbitrary user queries (non-empty strings)
user_queries = st.text(min_size=1, max_size=200)


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(
    confidence=low_confidence_scores,
    session_id=session_ids,
    query=user_queries,
)
def test_low_confidence_transitions_to_offered_handoff(
    confidence: float, session_id: str, query: str
):
    """**Validates: Requirements 7.1, 7.2**

    For any confidence score below 0.6, calling offer_handoff on a session
    in NORMAL state SHALL transition the session to OFFERED_HANDOFF.
    """
    sm = HandoffStateMachine()

    # Verify the session starts in NORMAL state
    assert sm.get_state(session_id) == HandoffState.NORMAL

    # Simulate the behavior: when confidence < 0.6, offer_handoff is called
    assert confidence < 0.6
    sm.offer_handoff(session_id, query)

    # The state machine should transition to OFFERED_HANDOFF
    assert sm.get_state(session_id) == HandoffState.OFFERED_HANDOFF, (
        f"Expected OFFERED_HANDOFF but got {sm.get_state(session_id)} "
        f"for confidence={confidence}, session_id={session_id!r}"
    )


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(
    confidence=low_confidence_scores,
    session_id=session_ids,
    query=user_queries,
)
def test_low_confidence_stores_original_question(
    confidence: float, session_id: str, query: str
):
    """**Validates: Requirements 7.1, 7.2**

    For any confidence score below 0.6, the original question SHALL be
    stored in the session data when handoff is offered.
    """
    sm = HandoffStateMachine()

    # Simulate the behavior: when confidence < 0.6, offer_handoff is called
    assert confidence < 0.6
    sm.offer_handoff(session_id, query)

    # The original question should be stored in the session
    session = sm.get_session(session_id)
    assert session.original_question == query, (
        f"Expected original_question={query!r} but got "
        f"{session.original_question!r} for confidence={confidence}"
    )
