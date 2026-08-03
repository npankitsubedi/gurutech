"""Unit tests for embedding model wrapper and vector store.

Tests the batch processing logic, lazy loading patterns,
and ChromaDB operations without requiring the actual
sentence-transformers model to be loaded.
"""

import os
import shutil
import sys
import tempfile
from unittest.mock import MagicMock, patch

import pytest

# Mock sentence_transformers before importing our module
mock_st_module = MagicMock()
sys.modules.setdefault("sentence_transformers", mock_st_module)

from app.rag.embeddings import EMBEDDING_BATCH_SIZE, EmbeddingModel
from app.rag.vectorstore import CHROMA_BATCH_SIZE, VectorStore


class TestEmbeddingModel:
    """Tests for the EmbeddingModel wrapper."""

    def test_lazy_loading_no_model_at_init(self):
        """Model should NOT be loaded at instantiation time."""
        with patch("app.rag.embeddings.SentenceTransformer") as mock_st:
            model = EmbeddingModel(model_name="test-model")
            # SentenceTransformer should not have been called yet
            mock_st.assert_not_called()
            assert model._model is None

    def test_lazy_loading_model_loaded_on_first_encode(self):
        """Model should be loaded on first encode() call."""
        with patch("app.rag.embeddings.SentenceTransformer") as mock_st:
            import numpy as np

            mock_instance = MagicMock()
            mock_instance.encode.return_value = np.array([[0.1, 0.2, 0.3]])
            mock_st.return_value = mock_instance

            model = EmbeddingModel(model_name="test-model")
            model.encode(["hello"])

            # Now the model should have been loaded
            mock_st.assert_called_once_with("test-model", device="cpu")

    def test_cpu_device_explicitly_set(self):
        """Model should always be loaded with device='cpu'."""
        with patch("app.rag.embeddings.SentenceTransformer") as mock_st:
            import numpy as np

            mock_instance = MagicMock()
            mock_instance.encode.return_value = np.array([[0.1, 0.2, 0.3]])
            mock_st.return_value = mock_instance

            model = EmbeddingModel(model_name="any-model")
            model.encode(["test"])

            mock_st.assert_called_once_with("any-model", device="cpu")

    def test_encode_empty_list_returns_empty(self):
        """Encoding an empty list should return an empty list without loading model."""
        with patch("app.rag.embeddings.SentenceTransformer") as mock_st:
            model = EmbeddingModel(model_name="test-model")
            result = model.encode([])
            assert result == []
            # Model should not be loaded for empty input
            mock_st.assert_not_called()

    def test_encode_single_text(self):
        """Encoding a single text should return one embedding vector."""
        with patch("app.rag.embeddings.SentenceTransformer") as mock_st:
            import numpy as np

            mock_instance = MagicMock()
            mock_instance.encode.return_value = np.array([[0.1, 0.2, 0.3]])
            mock_st.return_value = mock_instance

            model = EmbeddingModel(model_name="test-model")
            result = model.encode(["hello world"])

            assert len(result) == 1
            assert result[0] == [0.1, 0.2, 0.3]

    def test_encode_batches_large_input(self):
        """Inputs larger than EMBEDDING_BATCH_SIZE should be split into batches."""
        with patch("app.rag.embeddings.SentenceTransformer") as mock_st:
            import numpy as np

            mock_instance = MagicMock()
            # Return different embeddings for each batch call
            mock_instance.encode.side_effect = [
                np.array([[float(i)] * 3 for i in range(EMBEDDING_BATCH_SIZE)]),
                np.array([[float(i + EMBEDDING_BATCH_SIZE)] * 3 for i in range(10)]),
            ]
            mock_st.return_value = mock_instance

            model = EmbeddingModel(model_name="test-model")
            texts = [f"text_{i}" for i in range(EMBEDDING_BATCH_SIZE + 10)]
            result = model.encode(texts)

            # Should have called encode twice (one full batch + one partial)
            assert mock_instance.encode.call_count == 2
            # First call should have exactly EMBEDDING_BATCH_SIZE texts
            first_call_args = mock_instance.encode.call_args_list[0]
            assert len(first_call_args[0][0]) == EMBEDDING_BATCH_SIZE
            # Second call should have the remaining 10 texts
            second_call_args = mock_instance.encode.call_args_list[1]
            assert len(second_call_args[0][0]) == 10
            # Total results should match input size
            assert len(result) == EMBEDDING_BATCH_SIZE + 10

    def test_batch_size_constant_is_32(self):
        """Embedding batch size should be 32 as per resource constraints."""
        assert EMBEDDING_BATCH_SIZE == 32

    def test_encode_returns_python_lists(self):
        """Encode should return plain Python lists, not numpy arrays."""
        with patch("app.rag.embeddings.SentenceTransformer") as mock_st:
            import numpy as np

            mock_instance = MagicMock()
            mock_instance.encode.return_value = np.array(
                [[0.1, 0.2, 0.3], [0.4, 0.5, 0.6]]
            )
            mock_st.return_value = mock_instance

            model = EmbeddingModel(model_name="test-model")
            result = model.encode(["text1", "text2"])

            # Each embedding should be a plain Python list
            for embedding in result:
                assert isinstance(embedding, list)
                for val in embedding:
                    assert isinstance(val, float)


class TestVectorStore:
    """Tests for the VectorStore ChromaDB wrapper."""

    @pytest.fixture
    def temp_dir(self):
        """Create a temporary directory for ChromaDB storage."""
        tmp = tempfile.mkdtemp()
        yield tmp
        shutil.rmtree(tmp, ignore_errors=True)

    @pytest.fixture
    def store(self, temp_dir):
        """Create a VectorStore instance with a temporary persist directory."""
        return VectorStore(
            collection_name="test_collection",
            persist_directory=temp_dir,
        )

    def test_batch_size_constant_is_50(self):
        """ChromaDB batch insert size should be 50 as per resource constraints."""
        assert CHROMA_BATCH_SIZE == 50

    def test_create_collection(self, store):
        """Should create a new collection."""
        collection = store.collection
        assert collection is not None
        assert store.count() == 0

    def test_add_documents_empty(self, store):
        """Adding empty documents should be a no-op."""
        store.add_documents(ids=[], documents=[], embeddings=[])
        assert store.count() == 0

    def test_add_and_query_documents(self, store):
        """Should add documents and retrieve them via query."""
        ids = ["doc_1", "doc_2", "doc_3"]
        documents = [
            "Python is a programming language",
            "JavaScript runs in the browser",
            "Rust is a systems language",
        ]
        # Simple 3-dimensional embeddings for testing
        embeddings = [
            [1.0, 0.0, 0.0],
            [0.0, 1.0, 0.0],
            [0.0, 0.0, 1.0],
        ]

        store.add_documents(ids=ids, documents=documents, embeddings=embeddings)
        assert store.count() == 3

        # Query with an embedding close to the first document
        results = store.query(query_embedding=[0.9, 0.1, 0.0], n_results=2)

        assert "documents" in results
        assert "distances" in results
        assert len(results["documents"][0]) == 2

    def test_add_documents_with_metadata(self, store):
        """Should store and return metadata with documents."""
        ids = ["doc_1"]
        documents = ["Test document"]
        embeddings = [[1.0, 0.0, 0.0]]
        metadatas = [{"source": "test.json", "section": "intro"}]

        store.add_documents(
            ids=ids, documents=documents, embeddings=embeddings, metadatas=metadatas
        )

        results = store.query(query_embedding=[1.0, 0.0, 0.0], n_results=1)
        assert results["metadatas"][0][0]["source"] == "test.json"
        assert results["metadatas"][0][0]["section"] == "intro"

    def test_add_documents_batches_large_input(self, store):
        """Documents exceeding CHROMA_BATCH_SIZE should be inserted in batches."""
        num_docs = CHROMA_BATCH_SIZE + 20  # 70 documents
        ids = [f"doc_{i}" for i in range(num_docs)]
        documents = [f"Document number {i}" for i in range(num_docs)]
        embeddings = [[float(i) / num_docs, 0.0, 0.0] for i in range(num_docs)]

        store.add_documents(ids=ids, documents=documents, embeddings=embeddings)

        # All documents should be stored
        assert store.count() == num_docs

    def test_create_or_replace_collection(self, store):
        """Replacing a collection should remove all existing documents."""
        # Add some documents
        store.add_documents(
            ids=["doc_1"],
            documents=["Test"],
            embeddings=[[1.0, 0.0, 0.0]],
        )
        assert store.count() == 1

        # Replace the collection
        store.create_or_replace_collection()
        assert store.count() == 0

    def test_persistent_storage(self, temp_dir):
        """Data should persist across VectorStore instances."""
        # Create and add data
        store1 = VectorStore(
            collection_name="persist_test",
            persist_directory=temp_dir,
        )
        store1.add_documents(
            ids=["doc_1"],
            documents=["Persistent document"],
            embeddings=[[1.0, 0.0, 0.0]],
        )
        assert store1.count() == 1

        # Create a new instance pointing to the same directory
        store2 = VectorStore(
            collection_name="persist_test",
            persist_directory=temp_dir,
        )
        assert store2.count() == 1

    def test_cosine_distance_space(self, store):
        """Collection should use cosine distance metric."""
        # The collection metadata should specify cosine space
        metadata = store.collection.metadata
        assert metadata.get("hnsw:space") == "cosine"
