"""Unit tests for the retriever and confidence scoring module."""

from unittest.mock import MagicMock, patch

import pytest

from app.rag.retriever import Retriever, RetrievalResult


class TestRetrievalResult:
    """Tests for the RetrievalResult dataclass."""

    def test_default_values(self):
        """Default RetrievalResult should have empty lists and 0.0 confidence."""
        result = RetrievalResult()
        assert result.documents == []
        assert result.metadatas == []
        assert result.similarities == []
        assert result.confidence == 0.0

    def test_custom_values(self):
        """RetrievalResult should accept custom values."""
        result = RetrievalResult(
            documents=["doc1", "doc2"],
            metadatas=[{"source": "a.txt"}, {"source": "b.txt"}],
            similarities=[0.9, 0.8],
            confidence=0.85,
        )
        assert result.documents == ["doc1", "doc2"]
        assert result.metadatas == [{"source": "a.txt"}, {"source": "b.txt"}]
        assert result.similarities == [0.9, 0.8]
        assert result.confidence == 0.85


class TestRetriever:
    """Tests for the Retriever class."""

    def _make_retriever(self, mock_embed=None, mock_store=None, top_k=5):
        """Helper to create a Retriever with mock dependencies."""
        embedding_model = MagicMock()
        vector_store = MagicMock()

        if mock_embed is not None:
            embedding_model.encode.return_value = mock_embed
        else:
            # Default: return a dummy embedding
            embedding_model.encode.return_value = [[0.1] * 384]

        if mock_store is not None:
            vector_store.query.return_value = mock_store
        else:
            vector_store.query.return_value = {
                "documents": [["doc1", "doc2", "doc3", "doc4", "doc5"]],
                "metadatas": [
                    [
                        {"source": "a.txt"},
                        {"source": "b.txt"},
                        {"source": "c.txt"},
                        {"source": "d.txt"},
                        {"source": "e.txt"},
                    ]
                ],
                "distances": [[0.1, 0.2, 0.3, 0.4, 0.5]],
                "ids": [["id1", "id2", "id3", "id4", "id5"]],
            }

        return Retriever(
            embedding_model=embedding_model,
            vector_store=vector_store,
            top_k=top_k,
        )

    def test_retrieve_returns_correct_documents(self):
        """Retriever should return documents from ChromaDB query."""
        retriever = self._make_retriever()
        result = retriever.retrieve("what services do you offer?")

        assert result.documents == ["doc1", "doc2", "doc3", "doc4", "doc5"]

    def test_retrieve_returns_correct_metadatas(self):
        """Retriever should return metadatas from ChromaDB query."""
        retriever = self._make_retriever()
        result = retriever.retrieve("what services do you offer?")

        assert result.metadatas == [
            {"source": "a.txt"},
            {"source": "b.txt"},
            {"source": "c.txt"},
            {"source": "d.txt"},
            {"source": "e.txt"},
        ]

    def test_converts_distances_to_similarities(self):
        """Retriever should convert cosine distances to similarities (1 - distance)."""
        mock_store = {
            "documents": [["doc1", "doc2", "doc3"]],
            "metadatas": [[{}, {}, {}]],
            "distances": [[0.1, 0.3, 0.5]],
            "ids": [["id1", "id2", "id3"]],
        }
        retriever = self._make_retriever(mock_store=mock_store, top_k=3)
        result = retriever.retrieve("test query")

        assert result.similarities == pytest.approx([0.9, 0.7, 0.5])

    def test_confidence_is_mean_of_similarities(self):
        """Confidence should be the arithmetic mean of top-k similarities."""
        mock_store = {
            "documents": [["doc1", "doc2", "doc3", "doc4", "doc5"]],
            "metadatas": [[{}, {}, {}, {}, {}]],
            "distances": [[0.1, 0.2, 0.3, 0.4, 0.5]],
            "ids": [["id1", "id2", "id3", "id4", "id5"]],
        }
        retriever = self._make_retriever(mock_store=mock_store)
        result = retriever.retrieve("test query")

        # Similarities: [0.9, 0.8, 0.7, 0.6, 0.5]
        # Mean: (0.9 + 0.8 + 0.7 + 0.6 + 0.5) / 5 = 3.5 / 5 = 0.7
        assert result.confidence == pytest.approx(0.7)

    def test_confidence_bounded_at_zero(self):
        """Confidence should not go below 0.0 even with large distances."""
        mock_store = {
            "documents": [["doc1", "doc2"]],
            "metadatas": [[{}, {}]],
            "distances": [[1.5, 1.8]],  # distances > 1 produce negative similarities
            "ids": [["id1", "id2"]],
        }
        retriever = self._make_retriever(mock_store=mock_store, top_k=2)
        result = retriever.retrieve("test query")

        # Similarities: [-0.5, -0.8] → mean = -0.65 → clamped to 0.0
        assert result.confidence == 0.0

    def test_confidence_bounded_at_one(self):
        """Confidence should not exceed 1.0 even with negative distances."""
        mock_store = {
            "documents": [["doc1", "doc2"]],
            "metadatas": [[{}, {}]],
            "distances": [[-0.5, -0.3]],  # negative distances give sim > 1
            "ids": [["id1", "id2"]],
        }
        retriever = self._make_retriever(mock_store=mock_store, top_k=2)
        result = retriever.retrieve("test query")

        # Similarities: [1.5, 1.3] → mean = 1.4 → clamped to 1.0
        assert result.confidence == 1.0

    def test_confidence_with_zero_distances(self):
        """Perfect matches (distance=0) should give confidence=1.0."""
        mock_store = {
            "documents": [["doc1", "doc2", "doc3"]],
            "metadatas": [[{}, {}, {}]],
            "distances": [[0.0, 0.0, 0.0]],
            "ids": [["id1", "id2", "id3"]],
        }
        retriever = self._make_retriever(mock_store=mock_store, top_k=3)
        result = retriever.retrieve("test query")

        assert result.confidence == 1.0

    def test_empty_query_returns_empty_result(self):
        """An empty query should return an empty RetrievalResult."""
        retriever = self._make_retriever()
        result = retriever.retrieve("")

        assert result.documents == []
        assert result.similarities == []
        assert result.confidence == 0.0

    def test_whitespace_query_returns_empty_result(self):
        """A whitespace-only query should return an empty RetrievalResult."""
        retriever = self._make_retriever()
        result = retriever.retrieve("   ")

        assert result.documents == []
        assert result.confidence == 0.0

    def test_no_results_from_vectorstore(self):
        """If ChromaDB returns no results, should return empty RetrievalResult."""
        mock_store = {
            "documents": [[]],
            "metadatas": [[]],
            "distances": [[]],
            "ids": [[]],
        }
        retriever = self._make_retriever(mock_store=mock_store)
        result = retriever.retrieve("something obscure")

        assert result.documents == []
        assert result.similarities == []
        assert result.confidence == 0.0

    def test_embeds_query_with_embedding_model(self):
        """Retriever should call embedding_model.encode with the query."""
        embedding_model = MagicMock()
        embedding_model.encode.return_value = [[0.1] * 384]
        vector_store = MagicMock()
        vector_store.query.return_value = {
            "documents": [["doc1"]],
            "metadatas": [[{}]],
            "distances": [[0.2]],
            "ids": [["id1"]],
        }

        retriever = Retriever(
            embedding_model=embedding_model,
            vector_store=vector_store,
            top_k=5,
        )
        retriever.retrieve("hello world")

        embedding_model.encode.assert_called_once_with(["hello world"])

    def test_queries_vectorstore_with_embedding(self):
        """Retriever should pass the query embedding to VectorStore.query."""
        embedding_model = MagicMock()
        test_embedding = [0.5] * 384
        embedding_model.encode.return_value = [test_embedding]
        vector_store = MagicMock()
        vector_store.query.return_value = {
            "documents": [["doc1"]],
            "metadatas": [[{}]],
            "distances": [[0.1]],
            "ids": [["id1"]],
        }

        retriever = Retriever(
            embedding_model=embedding_model,
            vector_store=vector_store,
            top_k=5,
        )
        retriever.retrieve("test")

        vector_store.query.assert_called_once_with(
            query_embedding=test_embedding,
            n_results=5,
        )

    def test_top_k_parameter(self):
        """Retriever should use the configured top_k value."""
        retriever = self._make_retriever(top_k=3)
        assert retriever.top_k == 3

    def test_default_top_k_from_settings(self):
        """Retriever should default to settings.top_k when not specified."""
        embedding_model = MagicMock()
        vector_store = MagicMock()

        with patch("app.rag.retriever.settings") as mock_settings:
            mock_settings.top_k = 7
            retriever = Retriever(
                embedding_model=embedding_model,
                vector_store=vector_store,
            )
            assert retriever.top_k == 7

    def test_single_result(self):
        """Retriever should handle a single result correctly."""
        mock_store = {
            "documents": [["only doc"]],
            "metadatas": [[{"source": "solo.txt"}]],
            "distances": [[0.25]],
            "ids": [["id1"]],
        }
        retriever = self._make_retriever(mock_store=mock_store, top_k=5)
        result = retriever.retrieve("find me")

        assert result.documents == ["only doc"]
        assert result.similarities == pytest.approx([0.75])
        assert result.confidence == pytest.approx(0.75)

    def test_embedding_model_returns_empty(self):
        """If embedding model returns empty, should return empty result."""
        retriever = self._make_retriever(mock_embed=[])
        result = retriever.retrieve("test")

        assert result.documents == []
        assert result.confidence == 0.0

    def test_fewer_results_than_top_k(self):
        """When fewer documents exist than top_k, should return what's available."""
        mock_store = {
            "documents": [["doc1", "doc2"]],
            "metadatas": [[{"source": "a"}, {"source": "b"}]],
            "distances": [[0.1, 0.4]],
            "ids": [["id1", "id2"]],
        }
        retriever = self._make_retriever(mock_store=mock_store, top_k=5)
        result = retriever.retrieve("test")

        assert len(result.documents) == 2
        # Mean: (0.9 + 0.6) / 2 = 0.75
        assert result.confidence == pytest.approx(0.75)
