"""Unit tests for the RAG prompt construction module.

Tests verify:
- All retrieved chunks are included verbatim in the prompt
- Conversation history is limited to the most recent 10 messages
- The prompt contains the system instruction, context, history, and user query sections
- Edge cases: empty chunks, empty history, large history
"""

import pytest

from app.rag.prompt import (
    MAX_HISTORY_MESSAGES,
    _build_context_section,
    _build_history_section,
    _build_query_section,
    _build_system_instruction,
    _trim_history,
    build_prompt,
)
from app.schemas import ChatMessage


class TestBuildPrompt:
    """Tests for the main build_prompt function."""

    def test_basic_prompt_contains_all_sections(self):
        """A basic prompt should contain system instruction, context, and query."""
        chunks = ["Guru Technology provides AI services."]
        history: list[ChatMessage] = []
        query = "What services do you offer?"

        result = build_prompt(chunks, history, query)

        assert "SYSTEM INSTRUCTION:" in result
        assert "CONTEXT:" in result
        assert "USER QUERY:" in result
        assert query in result

    def test_all_chunks_included_verbatim(self):
        """Every retrieved chunk must appear verbatim in the prompt."""
        chunks = [
            "Guru Technology specializes in AI strategy.",
            "We serve the healthcare and agriculture sectors.",
            "Our team has 10+ years of experience.",
        ]
        history: list[ChatMessage] = []
        query = "Tell me about Guru Technology."

        result = build_prompt(chunks, history, query)

        for chunk in chunks:
            assert chunk in result

    def test_history_included_when_provided(self):
        """Conversation history should appear in the prompt when provided."""
        chunks = ["Some context."]
        history = [
            ChatMessage(role="user", content="Hello"),
            ChatMessage(role="assistant", content="Hi! How can I help?"),
        ]
        query = "What do you do?"

        result = build_prompt(chunks, history, query)

        assert "CONVERSATION HISTORY:" in result
        assert "Hello" in result
        assert "Hi! How can I help?" in result

    def test_no_history_section_when_empty(self):
        """When history is empty, the CONVERSATION HISTORY section should not appear."""
        chunks = ["Some context."]
        history: list[ChatMessage] = []
        query = "What services?"

        result = build_prompt(chunks, history, query)

        assert "CONVERSATION HISTORY:" not in result

    def test_history_trimmed_to_max_10(self):
        """History longer than 10 messages should be trimmed to most recent 10."""
        chunks = ["Context chunk."]
        # Create 15 messages with unique identifiers
        history = [
            ChatMessage(role="user", content=f"unique_msg_idx_{i:03d}")
            for i in range(15)
        ]
        query = "Latest question?"

        result = build_prompt(chunks, history, query)

        # The first 5 messages (0-4) should NOT be in the prompt
        for i in range(5):
            assert f"unique_msg_idx_{i:03d}" not in result

        # The last 10 messages (5-14) SHOULD be in the prompt
        for i in range(5, 15):
            assert f"unique_msg_idx_{i:03d}" in result

    def test_user_query_always_present(self):
        """The user query must always appear in the output."""
        query = "How much does your service cost?"
        result = build_prompt([], [], query)
        assert query in result

    def test_system_instruction_mentions_context_only(self):
        """System instruction should tell the LLM to answer only from context."""
        result = build_prompt(["chunk"], [], "query")
        assert "ONLY" in result
        assert "context" in result.lower()

    def test_prompt_structure_order(self):
        """Sections should appear in order: system, context, history, query."""
        chunks = ["A chunk."]
        history = [ChatMessage(role="user", content="Previous msg")]
        query = "Current question?"

        result = build_prompt(chunks, history, query)

        sys_pos = result.index("SYSTEM INSTRUCTION:")
        ctx_pos = result.index("CONTEXT:")
        hist_pos = result.index("CONVERSATION HISTORY:")
        query_pos = result.index("USER QUERY:")

        assert sys_pos < ctx_pos < hist_pos < query_pos


class TestBuildContextSection:
    """Tests for the context section builder."""

    def test_empty_chunks_shows_no_documents(self):
        """When no chunks are provided, context says no relevant docs found."""
        result = _build_context_section([])
        assert "No relevant documents found" in result

    def test_single_chunk_included(self):
        """A single chunk should be included with document delimiters."""
        result = _build_context_section(["Hello world."])
        assert "Hello world." in result
        assert "Document 1" in result

    def test_multiple_chunks_all_included(self):
        """All chunks should be included with numbered delimiters."""
        chunks = ["First.", "Second.", "Third."]
        result = _build_context_section(chunks)
        for i, chunk in enumerate(chunks, start=1):
            assert chunk in result
            assert f"Document {i}" in result

    def test_chunks_appear_verbatim(self):
        """Chunks with special characters should appear exactly as provided."""
        special_chunk = "Price: $500/hr\nContact: info@guru.tech\n\tIndented line"
        result = _build_context_section([special_chunk])
        assert special_chunk in result


class TestTrimHistory:
    """Tests for the history trimming function."""

    def test_short_history_unchanged(self):
        """History with fewer than max messages passes through unchanged."""
        history = [
            ChatMessage(role="user", content="Hi"),
            ChatMessage(role="assistant", content="Hello"),
        ]
        result = _trim_history(history)
        assert len(result) == 2
        assert result[0].content == "Hi"
        assert result[1].content == "Hello"

    def test_exact_max_history_unchanged(self):
        """History with exactly max messages passes through unchanged."""
        history = [
            ChatMessage(role="user", content=f"Msg {i}")
            for i in range(MAX_HISTORY_MESSAGES)
        ]
        result = _trim_history(history)
        assert len(result) == MAX_HISTORY_MESSAGES

    def test_over_max_history_trimmed(self):
        """History exceeding max is trimmed to the most recent messages."""
        history = [
            ChatMessage(role="user", content=f"Msg {i}")
            for i in range(15)
        ]
        result = _trim_history(history)
        assert len(result) == MAX_HISTORY_MESSAGES
        # Should keep the last 10 (indices 5-14)
        assert result[0].content == "Msg 5"
        assert result[-1].content == "Msg 14"

    def test_empty_history(self):
        """Empty history returns empty list."""
        result = _trim_history([])
        assert result == []


class TestBuildHistorySection:
    """Tests for the history section builder."""

    def test_user_messages_labeled(self):
        """User messages should be labeled with 'User:'."""
        history = [ChatMessage(role="user", content="My question")]
        result = _build_history_section(history)
        assert "User: My question" in result

    def test_assistant_messages_labeled(self):
        """Assistant messages should be labeled with 'Assistant:'."""
        history = [ChatMessage(role="assistant", content="My answer")]
        result = _build_history_section(history)
        assert "Assistant: My answer" in result

    def test_mixed_roles_preserve_order(self):
        """Messages of mixed roles should preserve their order."""
        history = [
            ChatMessage(role="user", content="Q1"),
            ChatMessage(role="assistant", content="A1"),
            ChatMessage(role="user", content="Q2"),
        ]
        result = _build_history_section(history)
        q1_pos = result.index("User: Q1")
        a1_pos = result.index("Assistant: A1")
        q2_pos = result.index("User: Q2")
        assert q1_pos < a1_pos < q2_pos


class TestBuildQuerySection:
    """Tests for the query section builder."""

    def test_query_included(self):
        """The user query should be in the section."""
        result = _build_query_section("What is Guru Technology?")
        assert "What is Guru Technology?" in result

    def test_query_section_has_label(self):
        """The section should start with USER QUERY label."""
        result = _build_query_section("question")
        assert result.startswith("USER QUERY:")


class TestBuildSystemInstruction:
    """Tests for the system instruction builder."""

    def test_instruction_not_empty(self):
        """System instruction should not be empty."""
        result = _build_system_instruction()
        assert len(result) > 0

    def test_instruction_starts_with_label(self):
        """System instruction should start with its label."""
        result = _build_system_instruction()
        assert result.startswith("SYSTEM INSTRUCTION:")

    def test_instruction_forbids_general_knowledge(self):
        """System instruction should tell LLM not to use general knowledge."""
        result = _build_system_instruction()
        assert "general knowledge" in result.lower()
