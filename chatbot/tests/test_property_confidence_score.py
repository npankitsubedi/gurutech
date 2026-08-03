"""Property-based test for confidence score computation.

Property 9: Confidence Score Computation
Validates: Requirements 6.4

For any set of top-k cosine similarity scores returned by the vector store,
the computed confidence score SHALL equal the arithmetic mean of those scores,
bounded between 0.0 and 1.0.
"""

import sys
from unittest.mock import MagicMock, patch

# Mock sentence_transformers before importing the retriever module
# since the dependency is not installed in the test environment
sys.modules.setdefault("sentence_transformers", MagicMock())

from hypothesis import given, settings, HealthCheck
from hypothesis import strategies as st

from app.rag.retriever import Retriever, RetrievalResult


# Strategy: generate lists of cosine distance values.
# ChromaDB returns cosine distances. We use floats between -0.5 and 2.0
# to test edge cases where distances can produce similarities > 1.0 or < 0.0.
distance_lists = st.lists(
    st.floats(min_value=-0.5, max_value=2.0, allow_nan=False, allow_infinity=False),
    min_size=1,
    max_size=10,
)


def _make_retriever_with_distances(distances: list[float]) -> Retriever:
    """Create a Retriever with mocked dependencies returning specified distances."""
    embedding_model = MagicMock()
    embedding_model.encode.return_value = [[0.1] * 384]

    vector_store = MagicMock()
    n = len(distances)
    vector_store.query.return_value = {
        "documents": [[f"doc{i}" for i in range(n)]],
        "metadatas": [[{"source": f"src{i}.txt"} for i in range(n)]],
        "distances": [distances],
        "ids": [[f"id{i}" for i in range(n)]],
    }

    return Retriever(
        embedding_model=embedding_model,
        vector_store=vector_store,
        top_k=n,
    )


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(distances=distance_lists)
def test_confidence_equals_clamped_mean_of_similarities(distances: list[float]):
    """**Validates: Requirements 6.4**

    For any set of top-k cosine distance values returned by the vector store,
    the computed confidence score SHALL equal the arithmetic mean of the
    corresponding similarity scores (1.0 - distance), clamped to [0.0, 1.0].
    """
    retriever = _make_retriever_with_distances(distances)
    result = retriever.retrieve("test query")

    # Compute expected confidence
    similarities = [1.0 - d for d in distances]
    expected_mean = sum(similarities) / len(similarities)
    expected_confidence = max(0.0, min(1.0, expected_mean))

    assert result.confidence == expected_confidence, (
        f"Expected confidence {expected_confidence} but got {result.confidence}. "
        f"Distances: {distances}, Similarities: {similarities}"
    )


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(distances=distance_lists)
def test_confidence_bounded_between_zero_and_one(distances: list[float]):
    """**Validates: Requirements 6.4**

    For any set of top-k cosine distance values returned by the vector store,
    the computed confidence score SHALL always be bounded between 0.0 and 1.0.
    """
    retriever = _make_retriever_with_distances(distances)
    result = retriever.retrieve("test query")

    assert 0.0 <= result.confidence <= 1.0, (
        f"Confidence {result.confidence} is outside [0.0, 1.0] bounds. "
        f"Distances: {distances}"
    )
