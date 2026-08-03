"""ChromaDB vector store management for RAG pipeline.

Designed for 6GB RAM environments:
- Inserts documents in batches of max 50 to avoid memory spikes
- Uses persistent local storage (no external server required)
"""

import os
from typing import Any

import chromadb
from chromadb.config import Settings as ChromaSettings

from app.config import settings

# Maximum number of documents per ChromaDB add() call
CHROMA_BATCH_SIZE = 50


class VectorStore:
    """ChromaDB collection management for document storage and retrieval.

    Provides persistent local vector storage with operations for:
    - Creating/replacing collections
    - Adding documents with embeddings and metadata
    - Querying by embedding vector (top-k similarity search)
    """

    def __init__(
        self,
        collection_name: str = "knowledge_base",
        persist_directory: str | None = None,
    ):
        self._collection_name = collection_name
        self._persist_directory = persist_directory or self._resolve_persist_directory()
        self._client: chromadb.ClientAPI | None = None
        self._collection: chromadb.Collection | None = None

    def _resolve_persist_directory(self) -> str:
        """Resolve the ChromaDB persist directory to an absolute path."""
        persist_dir = settings.chroma_persist_directory
        # If relative, resolve from the chatbot module root
        if not os.path.isabs(persist_dir):
            chatbot_root = os.path.dirname(
                os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            )
            persist_dir = os.path.join(chatbot_root, persist_dir)
        return persist_dir

    @property
    def client(self) -> chromadb.ClientAPI:
        """Get or create the ChromaDB persistent client."""
        if self._client is None:
            os.makedirs(self._persist_directory, exist_ok=True)
            self._client = chromadb.PersistentClient(
                path=self._persist_directory,
                settings=ChromaSettings(anonymized_telemetry=False),
            )
        return self._client

    @property
    def collection(self) -> chromadb.Collection:
        """Get or create the collection."""
        if self._collection is None:
            self._collection = self.client.get_or_create_collection(
                name=self._collection_name,
                metadata={"hnsw:space": "cosine"},
            )
        return self._collection

    def create_or_replace_collection(self) -> chromadb.Collection:
        """Delete existing collection and create a fresh one.

        Used during re-indexing to ensure a clean state.

        Returns:
            The newly created ChromaDB collection.
        """
        # Delete existing collection if it exists
        try:
            self.client.delete_collection(name=self._collection_name)
        except ValueError:
            # Collection doesn't exist, that's fine
            pass

        self._collection = self.client.create_collection(
            name=self._collection_name,
            metadata={"hnsw:space": "cosine"},
        )
        return self._collection

    def add_documents(
        self,
        ids: list[str],
        documents: list[str],
        embeddings: list[list[float]],
        metadatas: list[dict[str, Any]] | None = None,
    ) -> None:
        """Add documents with their embeddings to the collection.

        Inserts in batches of max 50 documents per add() call to
        avoid memory spikes in resource-constrained environments.

        Args:
            ids: Unique identifiers for each document chunk.
            documents: The text content of each chunk.
            embeddings: Pre-computed embedding vectors for each chunk.
            metadatas: Optional metadata dicts for each chunk
                       (e.g., source file, section name).
        """
        if not ids:
            return

        # Process in batches of CHROMA_BATCH_SIZE to limit memory usage
        for i in range(0, len(ids), CHROMA_BATCH_SIZE):
            batch_ids = ids[i : i + CHROMA_BATCH_SIZE]
            batch_documents = documents[i : i + CHROMA_BATCH_SIZE]
            batch_embeddings = embeddings[i : i + CHROMA_BATCH_SIZE]

            kwargs: dict[str, Any] = {
                "ids": batch_ids,
                "documents": batch_documents,
                "embeddings": batch_embeddings,
            }
            if metadatas is not None:
                batch_metadatas = metadatas[i : i + CHROMA_BATCH_SIZE]
                kwargs["metadatas"] = batch_metadatas

            self.collection.add(**kwargs)

    def query(
        self,
        query_embedding: list[float],
        n_results: int | None = None,
    ) -> dict[str, Any]:
        """Query the collection by embedding vector for top-k similar documents.

        Args:
            query_embedding: The embedding vector of the query.
            n_results: Number of results to return (defaults to config top_k).

        Returns:
            Dict with keys:
                - documents: list of list of document texts
                - metadatas: list of list of metadata dicts
                - distances: list of list of distance scores (cosine distance)
                - ids: list of list of document IDs
        """
        if n_results is None:
            n_results = settings.top_k

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results,
            include=["documents", "metadatas", "distances"],
        )
        return results

    def count(self) -> int:
        """Return the number of documents in the collection."""
        return self.collection.count()
