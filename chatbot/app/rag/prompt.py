"""Prompt construction for the RAG pipeline.

Builds a structured LLM prompt that includes:
- System instruction (answer only from provided context)
- Context section with all retrieved chunks verbatim
- Conversation history (most recent 10 messages)
- User's current query

Designed for Requirements 6.2, 6.3, 6.5.
"""

from app.config import settings
from app.schemas import ChatMessage

# Maximum number of conversation history messages to include
MAX_HISTORY_MESSAGES = settings.max_history


def build_prompt(
    chunks: list[str],
    history: list[ChatMessage],
    user_query: str,
) -> str:
    """Build a structured LLM prompt with retrieved context and history.

    Args:
        chunks: Retrieved document chunks to include verbatim as context.
        history: Conversation history (list of ChatMessage objects).
        user_query: The user's current question.

    Returns:
        The fully constructed prompt string for the LLM.
    """
    sections: list[str] = []

    # System instruction
    sections.append(_build_system_instruction())

    # Context section with all retrieved chunks
    sections.append(_build_context_section(chunks))

    # Conversation history (limited to most recent 10 messages)
    trimmed_history = _trim_history(history)
    if trimmed_history:
        sections.append(_build_history_section(trimmed_history))

    # User's current query
    sections.append(_build_query_section(user_query))

    return "\n\n".join(sections)


def _build_system_instruction() -> str:
    """Build the system instruction section."""
    return (
        "SYSTEM INSTRUCTION:\n"
        "You are a helpful assistant for Guru Technology. "
        "Answer the user's question using ONLY the provided context below. "
        "Do NOT use any general knowledge or information outside of the provided context. "
        "If the context does not contain enough information to answer the question, "
        "say that you don't have enough information to answer."
    )


def _build_context_section(chunks: list[str]) -> str:
    """Build the context section with all retrieved chunks included verbatim.

    Each chunk is clearly delimited with markers for the LLM to parse.

    Args:
        chunks: List of document chunk strings to include.

    Returns:
        Formatted context section string.
    """
    if not chunks:
        return "CONTEXT:\nNo relevant documents found."

    context_parts: list[str] = ["CONTEXT:"]
    for i, chunk in enumerate(chunks, start=1):
        context_parts.append(f"--- Document {i} ---")
        context_parts.append(chunk)
        context_parts.append(f"--- End Document {i} ---")

    return "\n".join(context_parts)


def _trim_history(history: list[ChatMessage]) -> list[ChatMessage]:
    """Trim conversation history to the most recent N messages.

    Args:
        history: Full conversation history.

    Returns:
        The most recent MAX_HISTORY_MESSAGES messages.
    """
    if len(history) <= MAX_HISTORY_MESSAGES:
        return history
    return history[-MAX_HISTORY_MESSAGES:]


def _build_history_section(history: list[ChatMessage]) -> str:
    """Build the conversation history section.

    Args:
        history: Trimmed conversation history.

    Returns:
        Formatted history section string.
    """
    history_parts: list[str] = ["CONVERSATION HISTORY:"]
    for msg in history:
        role_label = "User" if msg.role == "user" else "Assistant"
        history_parts.append(f"{role_label}: {msg.content}")

    return "\n".join(history_parts)


def _build_query_section(user_query: str) -> str:
    """Build the current user query section.

    Args:
        user_query: The user's current question.

    Returns:
        Formatted query section string.
    """
    return f"USER QUERY:\n{user_query}"
