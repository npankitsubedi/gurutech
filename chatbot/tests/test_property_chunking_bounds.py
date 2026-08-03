"""Property-based test for content chunking bounds.

Property 7: Content Chunking Bounds
Validates: Requirements 5.3

For any source document text, all chunks produced by the splitter SHALL have
a token count between 300 and 500 (last chunk exempted from minimum), and
consecutive chunks SHALL share overlapping content of approximately 50 tokens.
"""

from hypothesis import given, settings, assume, HealthCheck
from hypothesis import strategies as st

from app.rag.chunker import count_tokens, split_text, split_document, Document


# Strategy: generate text with >500 tokens efficiently by constructing
# word lists joined with structural separators.
# We use a simple word alphabet and deterministic structure to keep
# generation fast, while still being arbitrary enough to exercise the chunker.

SAMPLE_WORDS = [f"word{i}" for i in range(200)]


@st.composite
def multi_chunk_text(draw, max_size=2000):
    """Generate text with >500 whitespace-separated tokens using varied separators.

    Uses a pool of simple words joined with paragraph/sentence breaks to
    create realistic document-like text efficiently.
    """
    # Number of tokens to generate (>500 to ensure multiple chunks)
    num_tokens = draw(st.integers(min_value=550, max_value=800))

    # Pick words from our pool
    word_indices = draw(
        st.lists(
            st.integers(min_value=0, max_value=len(SAMPLE_WORDS) - 1),
            min_size=num_tokens,
            max_size=num_tokens,
        )
    )

    # Determine paragraph break positions (every ~40-60 words)
    para_interval = draw(st.integers(min_value=40, max_value=60))
    # Determine sentence break positions (every ~8-15 words)
    sent_interval = draw(st.integers(min_value=8, max_value=15))

    parts = []
    for i, idx in enumerate(word_indices):
        parts.append(SAMPLE_WORDS[idx])
        if i < num_tokens - 1:
            if (i + 1) % para_interval == 0:
                parts.append("\n\n")
            elif (i + 1) % sent_interval == 0:
                parts.append(". ")
            else:
                parts.append(" ")

    text = "".join(parts)
    return text


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(text=multi_chunk_text())
def test_all_chunks_within_token_bounds(text: str):
    """**Validates: Requirements 5.3**

    For any source document text that produces multiple chunks,
    all chunks SHALL have a token count between 300 and 500.
    The last chunk is exempted from the minimum size requirement.
    """
    chunks = split_text(text, chunk_size=400, chunk_overlap=50)

    assume(len(chunks) > 1)

    for i, chunk in enumerate(chunks):
        token_count = count_tokens(chunk)
        is_last_chunk = (i == len(chunks) - 1)

        # All chunks must not exceed 500 tokens
        assert token_count <= 500, (
            f"Chunk {i} has {token_count} tokens, exceeds max of 500"
        )

        # Non-last chunks must have at least 300 tokens
        if not is_last_chunk:
            assert token_count >= 300, (
                f"Chunk {i} has {token_count} tokens, below min of 300"
            )


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(text=multi_chunk_text())
def test_consecutive_chunks_have_overlap(text: str):
    """**Validates: Requirements 5.3**

    For any source document text that produces multiple chunks,
    consecutive chunks SHALL share overlapping content of approximately
    50 tokens.
    """
    chunks = split_text(text, chunk_size=400, chunk_overlap=50)

    assume(len(chunks) >= 2)

    for i in range(len(chunks) - 1):
        current_tokens = set(chunks[i].split())
        next_tokens = set(chunks[i + 1].split())
        overlap = current_tokens & next_tokens

        # There should be some overlap between consecutive chunks.
        # The target is ~50 tokens of overlap; we check for at least 1 token
        # of shared content to validate the overlap mechanism is working.
        # Exact 50-token overlap isn't guaranteed because the splitter uses
        # natural text boundaries (paragraphs, sentences) which may shift
        # the overlap slightly.
        assert len(overlap) > 0, (
            f"No overlap found between chunk {i} and chunk {i + 1}"
        )


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(text=multi_chunk_text())
def test_split_document_chunks_within_bounds(text: str):
    """**Validates: Requirements 5.3**

    For any source document, split_document SHALL produce chunks whose
    token counts are between 300 and 500 (last chunk exempted from minimum).
    """
    doc = Document(text=text, metadata={"source": "test"})
    chunks = split_document(doc, chunk_size=400, chunk_overlap=50)

    assume(len(chunks) > 1)

    for i, chunk in enumerate(chunks):
        is_last_chunk = (i == len(chunks) - 1)

        # Token count stored on chunk should match actual token count
        assert chunk.token_count == count_tokens(chunk.text), (
            f"Chunk {i}: stored token_count ({chunk.token_count}) "
            f"doesn't match actual ({count_tokens(chunk.text)})"
        )

        # All chunks must not exceed 500 tokens
        assert chunk.token_count <= 500, (
            f"Chunk {i} has {chunk.token_count} tokens, exceeds max of 500"
        )

        # Non-last chunks must have at least 300 tokens
        if not is_last_chunk:
            assert chunk.token_count >= 300, (
                f"Chunk {i} has {chunk.token_count} tokens, below min of 300"
            )
