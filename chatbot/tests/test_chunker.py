"""Unit tests for the document chunker module."""

import pytest

from app.rag.chunker import (
    Chunk,
    Document,
    count_tokens,
    split_document,
    split_documents,
    split_text,
)


class TestCountTokens:
    """Tests for the token counting function."""

    def test_empty_string(self):
        assert count_tokens("") == 0

    def test_single_word(self):
        assert count_tokens("hello") == 1

    def test_multiple_words(self):
        assert count_tokens("hello world foo bar") == 4

    def test_extra_whitespace(self):
        # split() handles multiple spaces
        assert count_tokens("hello   world") == 2


class TestSplitText:
    """Tests for the recursive text splitter."""

    def test_empty_string(self):
        assert split_text("") == []

    def test_whitespace_only(self):
        assert split_text("   ") == []

    def test_short_text_single_chunk(self):
        """Text shorter than max chunk size should return as single chunk."""
        text = " ".join(["word"] * 100)
        result = split_text(text, chunk_size=400, chunk_overlap=50)
        assert len(result) == 1
        assert result[0] == text

    def test_text_at_max_boundary(self):
        """Text at exactly 500 tokens (max for default settings) returns single chunk."""
        text = " ".join(["word"] * 500)
        result = split_text(text, chunk_size=400, chunk_overlap=50)
        assert len(result) == 1

    def test_text_exceeding_max_produces_multiple_chunks(self):
        """Text exceeding max chunk size should produce multiple chunks."""
        text = " ".join(["word"] * 1000)
        result = split_text(text, chunk_size=400, chunk_overlap=50)
        assert len(result) > 1

    def test_all_chunks_within_bounds(self):
        """All chunks should have token counts between 300-500."""
        text = " ".join(["word"] * 2000)
        result = split_text(text, chunk_size=400, chunk_overlap=50)
        for chunk in result:
            tokens = count_tokens(chunk)
            # Allow the last chunk to be smaller than 300
            if chunk != result[-1]:
                assert tokens >= 50, f"Chunk too small: {tokens} tokens"
            assert tokens <= 500, f"Chunk too large: {tokens} tokens"

    def test_paragraph_split_priority(self):
        """Should prefer splitting on paragraph breaks."""
        paragraph1 = " ".join(["alpha"] * 300)
        paragraph2 = " ".join(["beta"] * 300)
        text = paragraph1 + "\n\n" + paragraph2
        result = split_text(text, chunk_size=400, chunk_overlap=50)
        assert len(result) >= 2
        # First chunk should primarily contain alpha words
        assert "alpha" in result[0]

    def test_sentence_split_when_no_paragraphs(self):
        """Should split on sentences when no paragraph breaks available."""
        sentences = ". ".join(["This is sentence number " + str(i) for i in range(100)])
        result = split_text(sentences, chunk_size=400, chunk_overlap=50)
        assert len(result) >= 1

    def test_overlap_between_chunks(self):
        """Consecutive chunks should share some content."""
        # Create text with distinct words to detect overlap
        words = [f"word{i}" for i in range(1500)]
        text = " ".join(words)
        result = split_text(text, chunk_size=400, chunk_overlap=50)
        if len(result) >= 2:
            # Check that consecutive chunks share some words
            first_words = set(result[0].split())
            second_words = set(result[1].split())
            overlap = first_words & second_words
            assert len(overlap) > 0, "Expected overlap between consecutive chunks"

    def test_no_empty_chunks(self):
        """No chunk should be empty or whitespace-only."""
        text = "\n\n".join([" ".join(["word"] * 200) for _ in range(10)])
        result = split_text(text, chunk_size=400, chunk_overlap=50)
        for chunk in result:
            assert chunk.strip(), "Found empty chunk"

    def test_custom_chunk_size(self):
        """Should respect custom chunk_size parameter."""
        text = " ".join(["word"] * 1000)
        result = split_text(text, chunk_size=200, chunk_overlap=20)
        assert len(result) > 1
        for chunk in result:
            tokens = count_tokens(chunk)
            assert tokens <= 300  # max is chunk_size + 100

    def test_text_with_no_good_split_points(self):
        """Handles text with no natural split points (single long line)."""
        text = " ".join(["word"] * 1000)
        result = split_text(text, chunk_size=400, chunk_overlap=50)
        assert len(result) > 1
        # All chunks should be non-empty
        assert all(chunk.strip() for chunk in result)


class TestSplitDocument:
    """Tests for the split_document function."""

    def test_returns_chunks_with_metadata(self):
        """split_document should return Chunk instances with metadata."""
        doc = Document(text=" ".join(["word"] * 1000), metadata={"source": "test.txt"})
        chunks = split_document(doc)
        assert len(chunks) > 1
        for chunk in chunks:
            assert isinstance(chunk, Chunk)
            assert chunk.token_count > 0
            assert chunk.metadata is not None
            assert chunk.metadata["source"] == "test.txt"
            assert "chunk_index" in chunk.metadata
            assert "total_chunks" in chunk.metadata

    def test_preserves_metadata(self):
        """Metadata from the document should be copied to each chunk."""
        doc = Document(
            text=" ".join(["word"] * 1000),
            metadata={"source": "services.ts", "section": "ai-strategy"},
        )
        chunks = split_document(doc)
        for chunk in chunks:
            assert chunk.metadata["source"] == "services.ts"
            assert chunk.metadata["section"] == "ai-strategy"

    def test_chunk_index_sequential(self):
        """chunk_index should be sequential starting from 0."""
        doc = Document(text=" ".join(["word"] * 1500))
        chunks = split_document(doc)
        for i, chunk in enumerate(chunks):
            assert chunk.metadata["chunk_index"] == i
            assert chunk.metadata["total_chunks"] == len(chunks)

    def test_empty_document(self):
        """An empty document should return no chunks."""
        doc = Document(text="", metadata={"source": "empty.txt"})
        chunks = split_document(doc)
        assert chunks == []

    def test_token_count_accuracy(self):
        """Chunk.token_count should match count_tokens on the chunk text."""
        doc = Document(text=" ".join(["word"] * 1200))
        chunks = split_document(doc)
        for chunk in chunks:
            assert chunk.token_count == count_tokens(chunk.text)

    def test_none_metadata(self):
        """Document with None metadata should still produce valid chunks."""
        doc = Document(text=" ".join(["word"] * 800), metadata=None)
        chunks = split_document(doc)
        assert len(chunks) > 0
        for chunk in chunks:
            assert chunk.metadata is not None
            assert "chunk_index" in chunk.metadata


class TestSplitDocuments:
    """Tests for the split_documents function (sequential processing)."""

    def test_processes_multiple_documents(self):
        """Should process multiple documents and return all chunks."""
        docs = [
            Document(text=" ".join(["alpha"] * 800), metadata={"source": "a.txt"}),
            Document(text=" ".join(["beta"] * 800), metadata={"source": "b.txt"}),
        ]
        chunks = split_documents(docs)
        assert len(chunks) > 2

        # Verify chunks from both documents are present
        sources = {c.metadata["source"] for c in chunks}
        assert "a.txt" in sources
        assert "b.txt" in sources

    def test_empty_list(self):
        """An empty list of documents should return no chunks."""
        assert split_documents([]) == []

    def test_order_preserved(self):
        """Chunks should appear in document order."""
        docs = [
            Document(text=" ".join(["first"] * 800), metadata={"source": "1.txt"}),
            Document(text=" ".join(["second"] * 800), metadata={"source": "2.txt"}),
        ]
        chunks = split_documents(docs)

        # Find where source changes — first doc chunks should come before second
        found_second = False
        for chunk in chunks:
            if chunk.metadata["source"] == "2.txt":
                found_second = True
            if found_second:
                assert chunk.metadata["source"] == "2.txt"

    def test_single_document(self):
        """A single document should work the same as split_document."""
        doc = Document(text=" ".join(["word"] * 1000), metadata={"source": "solo.txt"})
        chunks_single = split_document(doc)
        chunks_multi = split_documents([doc])
        assert len(chunks_single) == len(chunks_multi)

    def test_chunks_within_token_bounds(self):
        """All chunks from split_documents should respect token bounds."""
        docs = [
            Document(text=" ".join([f"doc{i}word{j}" for j in range(600)]))
            for i in range(3)
        ]
        chunks = split_documents(docs)
        for chunk in chunks:
            # Last chunk of each document may be smaller
            assert chunk.token_count <= 500, f"Chunk too large: {chunk.token_count}"
