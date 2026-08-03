"""Property-based test for RAG prompt construction.

Property 8: RAG Prompt Construction
Validates: Requirements 6.1, 6.2

For any user query and set of retrieved document chunks, the constructed LLM
prompt SHALL contain the full text of every retrieved chunk and the user's message.
"""

import sys
from unittest.mock import MagicMock

# Mock sentence_transformers before importing any app modules
# since the dependency may not be installed in the test environment
sys.modules.setdefault("sentence_transformers", MagicMock())
sys.modules.setdefault("chromadb", MagicMock())

from hypothesis import given, settings, HealthCheck
from hypothesis import strategies as st

from app.rag.prompt import build_prompt
from app.schemas import ChatMessage


# Strategy: generate chunk strings (max 10 chunks, max 200 chars each)
chunk_strategy = st.lists(
    st.text(min_size=1, max_size=200),
    min_size=0,
    max_size=10,
)

# Strategy: generate a user query string (non-empty, max 200 chars)
query_strategy = st.text(min_size=1, max_size=200)

# Strategy: generate conversation history (list of ChatMessage)
chat_message_strategy = st.builds(
    ChatMessage,
    role=st.sampled_from(["user", "assistant"]),
    content=st.text(min_size=1, max_size=200),
)

history_strategy = st.lists(
    chat_message_strategy,
    min_size=0,
    max_size=15,
)


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(
    chunks=chunk_strategy,
    user_query=query_strategy,
    history=history_strategy,
)
def test_prompt_contains_all_chunks(
    chunks: list[str],
    user_query: str,
    history: list[ChatMessage],
):
    """**Validates: Requirements 6.1, 6.2**

    For any user query and set of retrieved document chunks, the constructed
    LLM prompt SHALL contain the full text of every retrieved chunk.
    """
    prompt = build_prompt(chunks=chunks, history=history, user_query=user_query)

    for i, chunk in enumerate(chunks):
        assert chunk in prompt, (
            f"Chunk {i} not found in prompt. "
            f"Chunk text: {chunk!r:.100}"
        )


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(
    chunks=chunk_strategy,
    user_query=query_strategy,
    history=history_strategy,
)
def test_prompt_contains_user_query(
    chunks: list[str],
    user_query: str,
    history: list[ChatMessage],
):
    """**Validates: Requirements 6.1, 6.2**

    For any user query and set of retrieved document chunks, the constructed
    LLM prompt SHALL contain the user's message.
    """
    prompt = build_prompt(chunks=chunks, history=history, user_query=user_query)

    assert user_query in prompt, (
        f"User query not found in prompt. "
        f"Query: {user_query!r:.100}"
    )
