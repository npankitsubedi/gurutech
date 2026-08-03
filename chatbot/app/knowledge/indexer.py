"""Knowledge base indexer — orchestrates load → chunk → embed → store.

Processes documents sequentially for memory efficiency:
1. Load one source file at a time
2. Chunk the loaded documents
3. Embed chunks in batches of 32
4. Store in ChromaDB in batches of 50
5. Move to next file

This is inference-only: the embedding model is pre-trained and we only
call model.encode() on text. No training or fine-tuning occurs.
"""

import uuid

from app.rag.chunker import Chunk, split_documents
from app.rag.embeddings import EmbeddingModel
from app.rag.vectorstore import VectorStore

from .loader import load_source
from .sources import KnowledgeSource, get_all_sources


class IndexingResult:
    """Result of an indexing operation."""

    def __init__(self) -> None:
        self.documents_loaded: int = 0
        self.chunks_created: int = 0
        self.sources_processed: int = 0
        self.errors: list[str] = []

    @property
    def success(self) -> bool:
        return self.sources_processed > 0 and len(self.errors) == 0


def reindex(
    embedding_model: EmbeddingModel | None = None,
    vector_store: VectorStore | None = None,
    sources: list[KnowledgeSource] | None = None,
) -> IndexingResult:
    """Re-index the entire knowledge base.

    Replaces the existing vector store collection with freshly indexed
    content from all knowledge sources. Processes files sequentially
    to stay within memory constraints.

    Args:
        embedding_model: Optional EmbeddingModel instance (creates one if not provided).
        vector_store: Optional VectorStore instance (creates one if not provided).
        sources: Optional list of sources to index (defaults to all sources).

    Returns:
        IndexingResult with counts of documents and chunks processed.
    """
    result = IndexingResult()

    # Initialize components (lazy-loaded)
    if embedding_model is None:
        embedding_model = EmbeddingModel()
    if vector_store is None:
        vector_store = VectorStore()
    if sources is None:
        sources = get_all_sources()

    # Create a fresh collection (replaces existing data)
    vector_store.create_or_replace_collection()

    # Process each source file sequentially
    for source in sources:
        try:
            _index_source(source, embedding_model, vector_store, result)
            result.sources_processed += 1
        except Exception as e:
            result.errors.append(f"Error processing {source.source_name}: {str(e)}")

    return result


def _index_source(
    source: KnowledgeSource,
    embedding_model: EmbeddingModel,
    vector_store: VectorStore,
    result: IndexingResult,
) -> None:
    """Index a single source file: load → chunk → embed → store.

    Processes one source at a time to limit memory usage.
    Embeds in batches of 32, inserts into ChromaDB in batches of 50.

    Args:
        source: The knowledge source to index.
        embedding_model: The embedding model for encoding text.
        vector_store: The vector store for persistence.
        result: The IndexingResult to update with counts.
    """
    # Step 1: Load the source file into documents
    documents = load_source(source)
    if not documents:
        return

    result.documents_loaded += len(documents)

    # Step 2: Chunk the documents
    chunks = split_documents(documents)
    if not chunks:
        return

    result.chunks_created += len(chunks)

    # Step 3: Embed chunks in batches of 32 (handled internally by EmbeddingModel)
    chunk_texts = [chunk.text for chunk in chunks]
    embeddings = embedding_model.encode(chunk_texts)

    # Step 4: Store in ChromaDB in batches of 50 (handled internally by VectorStore)
    ids = [f"{source.source_name}_{uuid.uuid4().hex[:12]}" for _ in chunks]
    metadatas = [_chunk_metadata(chunk) for chunk in chunks]

    vector_store.add_documents(
        ids=ids,
        documents=chunk_texts,
        embeddings=embeddings,
        metadatas=metadatas,
    )


def _chunk_metadata(chunk: Chunk) -> dict:
    """Convert chunk metadata to a flat dict suitable for ChromaDB.

    ChromaDB requires metadata values to be strings, ints, floats, or bools.
    """
    metadata: dict = {}

    if chunk.metadata:
        for key, value in chunk.metadata.items():
            if isinstance(value, (str, int, float, bool)):
                metadata[key] = value
            else:
                metadata[key] = str(value)

    return metadata
