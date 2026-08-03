"""Embedding model wrapper using sentence-transformers.

Designed for 6GB RAM environments:
- Lazy loads the model only on first use (not at import time)
- Explicitly uses CPU to prevent GPU allocation attempts
- Processes embeddings in batches of max 32 to limit peak memory
"""

from sentence_transformers import SentenceTransformer

from app.config import settings

# Maximum number of documents to encode in a single batch
EMBEDDING_BATCH_SIZE = 32


class EmbeddingModel:
    """Wrapper around the pre-trained all-MiniLM-L6-v2 sentence-transformer.

    Uses lazy loading: the ~90MB model is only loaded into memory on
    the first call to encode() or dimension, not at module import time.
    Explicitly sets device="cpu" to prevent GPU allocation attempts.
    Processes texts in batches of 32 to limit peak memory usage.
    """

    def __init__(self, model_name: str | None = None):
        self._model_name = model_name or settings.embedding_model
        self._model: SentenceTransformer | None = None

    @property
    def model(self) -> SentenceTransformer:
        """Lazy-load the model on first access with CPU-only inference."""
        if self._model is None:
            self._model = SentenceTransformer(
                self._model_name, device="cpu"
            )
        return self._model

    def encode(self, texts: list[str]) -> list[list[float]]:
        """Encode a list of texts into embedding vectors.

        Processes texts in batches of max 32 documents to limit
        peak memory usage in resource-constrained environments.

        Args:
            texts: List of text strings to embed.

        Returns:
            List of embedding vectors (each a list of floats).
            For all-MiniLM-L6-v2, each vector has 384 dimensions.
        """
        if not texts:
            return []

        all_embeddings: list[list[float]] = []

        # Process in batches of EMBEDDING_BATCH_SIZE to limit memory
        for i in range(0, len(texts), EMBEDDING_BATCH_SIZE):
            batch = texts[i : i + EMBEDDING_BATCH_SIZE]
            batch_embeddings = self.model.encode(
                batch, show_progress_bar=False
            )
            # Convert numpy arrays to plain Python lists of floats
            all_embeddings.extend(
                embedding.tolist() for embedding in batch_embeddings
            )

        return all_embeddings

    @property
    def dimension(self) -> int:
        """Return the embedding dimension of the loaded model."""
        return self.model.get_sentence_embedding_dimension()
