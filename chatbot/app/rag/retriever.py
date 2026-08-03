"""Top-k retrieval and confidence scoring for the RAG pipeline.

Designed for 6GB RAM environments:
- Single query at a time (no batch queries) to keep memory predictable
- Confidence computed as mean of top-k cosine similarities, bounded [0.0, 1.0]
"""

from dataclasses import dataclass, field
from typing import Any

from app.config import settings
from app.rag.embeddings import EmbeddingModel
from app.rag.vectorstore import VectorStore


@dataclass
class RetrievalResult:
    """Result of a top-k retrieval query.

    Attributes:
        documents: The text content of retrieved document chunks.
        metadatas: Metadata dicts for each retrieved chunk.
        similarities: Cosine similarity scores for each retrieved chunk.
        confidence: Mean of top-k cosine similarities, bounded [0.0, 1.0].
    """

    documents: list[str] = field(default_factory=list)
    metadatas: list[dict[str, Any]] = field(default_factory=list)
    similarities: list[float] = field(default_factory=list)
    confidence: float = 0.0


class Retriever:
    """Top-k retrieval from ChromaDB with confidence scoring.

    Accepts a query string, embeds it, retrieves the top-k most similar
    document chunks, converts cosine distances to similarities, and
    computes a confidence score as the arithmetic mean of those similarities.

    Processes a single query at a time (no batch queries) to maintain
    predictable memory usage.
    """

    def __init__(
        self,
        embedding_model: EmbeddingModel | None = None,
        vector_store: VectorStore | None = None,
        top_k: int | None = None,
    ):
        self._embedding_model = embedding_model or EmbeddingModel()
        self._vector_store = vector_store or VectorStore()
        self._top_k = top_k if top_k is not None else settings.top_k

    @property
    def top_k(self) -> int:
        """Number of results to retrieve."""
        return self._top_k

    def retrieve(self, query: str) -> RetrievalResult:
        """Retrieve top-k relevant document chunks for a query.

        Steps:
        1. Embed the query using the embedding model
        2. Query ChromaDB for top-k results
        3. Convert cosine distances to similarities (1 - distance)
        4. Compute confidence as arithmetic mean of similarities
        5. Clamp confidence to [0.0, 1.0]

        Args:
            query: The user's question or search string.

        Returns:
            RetrievalResult with documents, metadatas, similarities,
            and confidence score.
        """
        if not query or not query.strip():
            return RetrievalResult()

        # Step 1: Embed the query
        query_embeddings = self._embedding_model.encode([query])
        if not query_embeddings:
            return RetrievalResult()
        query_embedding = query_embeddings[0]

        # Step 2: Query ChromaDB for top-k results
        results = self._vector_store.query(
            query_embedding=query_embedding,
            n_results=self._top_k,
        )

        # Extract results from ChromaDB response format
        # ChromaDB returns nested lists: results["documents"][0] is the list for the first query
        documents = results.get("documents", [[]])[0] or []
        metadatas = results.get("metadatas", [[]])[0] or []
        distances = results.get("distances", [[]])[0] or []

        if not documents:
            return RetrievalResult()

        # Step 3: Convert cosine distances to similarities
        # ChromaDB returns cosine distances; similarity = 1 - distance
        similarities = [1.0 - d for d in distances]

        # Step 4: Compute confidence as arithmetic mean of similarities
        confidence = sum(similarities) / len(similarities)

        # Step 5: Clamp confidence to [0.0, 1.0]
        confidence = max(0.0, min(1.0, confidence))

        return RetrievalResult(
            documents=documents,
            metadatas=metadatas,
            similarities=similarities,
            confidence=confidence,
        )
