"""Property-based test for conversation history bounded.

Property 10: Conversation History Bounded
Validates: Requirements 6.5

For any conversation history of length N, the history passed to the LLM prompt
SHALL contain at most 10 messages, and they SHALL be the 10 most recent messages.
"""

import sys
from unittest.mock import MagicMock

# Mock sentence_transformers before importing modules that depend on it
sys.modules.setdefault("sentence_transformers", MagicMock())

from hypothesis import given, settings, HealthCheck
from hypothesis import strategies as st

from app.rag.prompt import build_prompt, _trim_history, MAX_HISTORY_MESSAGES
from app.schemas import ChatMessage


# Strategy: generate a ChatMessage with a role and content containing a unique marker
chat_message_strategy = st.builds(
    ChatMessage,
    role=st.sampled_from(["user", "assistant"]),
    content=st.text(
        alphabet=st.characters(whitelist_categories=("L", "N", "P", "Z")),
        min_size=1,
        max_size=200,
    ),
)

# Strategy: generate conversation histories of varying lengths (0 to 30)
history_strategy = st.lists(
    chat_message_strategy,
    min_size=0,
    max_size=30,
)


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(history=history_strategy)
def test_history_in_prompt_at_most_10_messages(history: list[ChatMessage]):
    """**Validates: Requirements 6.5**

    For any conversation history of length N, the history passed to the LLM
    prompt SHALL contain at most 10 messages.
    """
    trimmed = _trim_history(history)

    assert len(trimmed) <= MAX_HISTORY_MESSAGES, (
        f"Trimmed history has {len(trimmed)} messages, "
        f"exceeds maximum of {MAX_HISTORY_MESSAGES}. "
        f"Original history length: {len(history)}"
    )


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(history=history_strategy)
def test_history_contains_most_recent_messages(history: list[ChatMessage]):
    """**Validates: Requirements 6.5**

    For any conversation history of length N > 10, the history passed to the
    LLM prompt SHALL be the 10 most recent messages. For N <= 10, all messages
    SHALL be included.
    """
    trimmed = _trim_history(history)

    if len(history) <= MAX_HISTORY_MESSAGES:
        # All messages should be included
        assert len(trimmed) == len(history), (
            f"Expected all {len(history)} messages to be included, "
            f"but got {len(trimmed)}"
        )
        for i, msg in enumerate(trimmed):
            assert msg.role == history[i].role
            assert msg.content == history[i].content
    else:
        # Only the most recent 10 should be included
        assert len(trimmed) == MAX_HISTORY_MESSAGES
        expected_start = len(history) - MAX_HISTORY_MESSAGES
        for i, msg in enumerate(trimmed):
            expected_msg = history[expected_start + i]
            assert msg.role == expected_msg.role, (
                f"At position {i}: expected role '{expected_msg.role}' "
                f"but got '{msg.role}'"
            )
            assert msg.content == expected_msg.content, (
                f"At position {i}: expected content '{expected_msg.content}' "
                f"but got '{msg.content}'"
            )


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(history=history_strategy)
def test_history_order_preserved_in_prompt(history: list[ChatMessage]):
    """**Validates: Requirements 6.5**

    For any conversation history, the messages included in the prompt SHALL
    preserve their original order (oldest first among the included ones).
    """
    chunks = ["Test context chunk."]
    user_query = "Test question?"

    prompt = build_prompt(chunks, history, user_query)

    # Get the trimmed history that should appear in the prompt
    trimmed = _trim_history(history)

    if not trimmed:
        # No history means no CONVERSATION HISTORY section
        assert "CONVERSATION HISTORY:" not in prompt
        return

    # Verify messages appear in order within the prompt
    last_pos = -1
    for msg in trimmed:
        role_label = "User" if msg.role == "user" else "Assistant"
        search_str = f"{role_label}: {msg.content}"
        pos = prompt.find(search_str, last_pos + 1)
        assert pos > last_pos, (
            f"Message '{search_str}' not found in expected order. "
            f"Last position: {last_pos}, history length: {len(history)}"
        )
        last_pos = pos


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(history=history_strategy)
def test_excluded_messages_not_in_prompt(history: list[ChatMessage]):
    """**Validates: Requirements 6.5**

    For any conversation history of length N > 10, messages older than the
    most recent 10 SHALL NOT appear in the prompt.
    """
    if len(history) <= MAX_HISTORY_MESSAGES:
        # No messages are excluded in this case, nothing to verify
        return

    chunks = ["Test context chunk."]
    user_query = "Test question?"

    prompt = build_prompt(chunks, history, user_query)

    # The excluded messages are history[0:N-10]
    excluded_count = len(history) - MAX_HISTORY_MESSAGES
    excluded = history[:excluded_count]

    for msg in excluded:
        role_label = "User" if msg.role == "user" else "Assistant"
        formatted_msg = f"{role_label}: {msg.content}"
        # Only check that the formatted message doesn't appear if it's unique
        # (not duplicated in the included messages)
        included = history[excluded_count:]
        included_formatted = [
            f"{'User' if m.role == 'user' else 'Assistant'}: {m.content}"
            for m in included
        ]
        if formatted_msg not in included_formatted:
            assert formatted_msg not in prompt, (
                f"Excluded message '{formatted_msg}' found in prompt. "
                f"History length: {len(history)}, excluded index: "
                f"{history.index(msg)}"
            )
