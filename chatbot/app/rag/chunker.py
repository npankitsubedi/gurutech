"""Document chunker for the RAG pipeline.

Implements recursive text splitting with configurable chunk size and overlap.
Splits on paragraph breaks first, then sentences, then words to preserve
natural text boundaries.

Key constraints:
- Target chunk size: 400 tokens
- Acceptable range: 300-500 tokens
- Overlap: ~50 tokens between consecutive chunks
- Documents processed sequentially (one at a time) for memory efficiency
"""

from dataclasses import dataclass


@dataclass
class Document:
    """A document with text content and metadata."""

    text: str
    metadata: dict | None = None


@dataclass
class Chunk:
    """A chunk of text with metadata indicating its source."""

    text: str
    token_count: int
    metadata: dict | None = None


def count_tokens(text: str) -> int:
    """Count tokens using whitespace splitting (tokens ≈ words).

    This is a fast approximation. For production use with specific models,
    you might replace this with a proper tokenizer (e.g., tiktoken).
    """
    if not text or not text.strip():
        return 0
    return len(text.split())


def split_text(
    text: str, chunk_size: int = 400, chunk_overlap: int = 50
) -> list[str]:
    """Split text into chunks using recursive text splitting.

    Strategy: split on paragraph breaks first, then sentences, then words.
    Each chunk targets `chunk_size` tokens (range: 300-500 for default settings)
    with approximately `chunk_overlap` tokens of overlap between consecutive chunks.

    Args:
        text: The source text to split.
        chunk_size: Target number of tokens per chunk (default 400).
        chunk_overlap: Number of overlapping tokens between consecutive chunks (default 50).

    Returns:
        A list of text chunks. Returns a single-element list if the text
        is shorter than or equal to the maximum chunk size.
        The last chunk may be smaller than the minimum if remaining text is insufficient.
    """
    text = text.strip()
    if not text:
        return []

    token_count = count_tokens(text)
    max_chunk_size = chunk_size + 100  # 500 for default settings
    min_chunk_size = chunk_size - 100  # 300 for default settings

    # If text fits within max chunk size, return as single chunk
    if token_count <= max_chunk_size:
        return [text]

    # Separators in priority order: paragraphs, sentences, words
    separators = ["\n\n", "\n", ". ", "? ", "! ", "; ", ", ", " "]

    chunks = _recursive_split(text, chunk_size, chunk_overlap, separators)

    # Post-process: merge any undersized non-final chunks with neighbors
    chunks = _enforce_minimum_size(chunks, min_chunk_size, max_chunk_size)

    return chunks


def split_document(
    document: Document, chunk_size: int = 400, chunk_overlap: int = 50
) -> list[Chunk]:
    """Split a single document into chunks with metadata preserved.

    Processes one document at a time to avoid holding multiple large
    documents in memory simultaneously.

    Args:
        document: A Document instance with text and optional metadata.
        chunk_size: Target number of tokens per chunk (default 400).
        chunk_overlap: Overlap tokens between consecutive chunks (default 50).

    Returns:
        A list of Chunk instances with token counts and source metadata.
    """
    text_chunks = split_text(document.text, chunk_size, chunk_overlap)

    chunks = []
    for i, text in enumerate(text_chunks):
        chunk_metadata = dict(document.metadata) if document.metadata else {}
        chunk_metadata["chunk_index"] = i
        chunk_metadata["total_chunks"] = len(text_chunks)

        chunks.append(
            Chunk(
                text=text,
                token_count=count_tokens(text),
                metadata=chunk_metadata,
            )
        )

    return chunks


def split_documents(
    documents: list[Document], chunk_size: int = 400, chunk_overlap: int = 50
) -> list[Chunk]:
    """Split multiple documents into chunks, processing sequentially.

    Processes documents one at a time to avoid holding multiple large
    documents in memory. Each document is fully chunked before moving
    to the next.

    Args:
        documents: List of Document instances to process.
        chunk_size: Target number of tokens per chunk (default 400).
        chunk_overlap: Overlap tokens between consecutive chunks (default 50).

    Returns:
        A flat list of all chunks from all documents, in order.
    """
    all_chunks: list[Chunk] = []

    for document in documents:
        # Process one document at a time — sequential processing
        doc_chunks = split_document(document, chunk_size, chunk_overlap)
        all_chunks.extend(doc_chunks)

    return all_chunks


def _recursive_split(
    text: str,
    chunk_size: int,
    chunk_overlap: int,
    separators: list[str],
) -> list[str]:
    """Recursively split text using the given separators in priority order.

    Tries the first separator. If segments are still too large, recurses
    with the next separator. Merges small segments together to reach the
    target chunk size.
    """
    max_chunk_size = chunk_size + 100

    # Find the best separator that actually splits the text
    separator = None
    for sep in separators:
        if sep in text:
            separator = sep
            break

    # If no separator works, force-split by token count
    if separator is None:
        return _force_split_by_tokens(text, chunk_size, chunk_overlap)

    # Split on the chosen separator
    segments = text.split(separator)
    # Re-attach separator to segments (except the last one) to preserve text
    segments_with_sep = []
    for i, segment in enumerate(segments):
        if i < len(segments) - 1:
            segments_with_sep.append(segment + separator)
        else:
            segments_with_sep.append(segment)

    # Merge segments into chunks targeting chunk_size tokens
    chunks = _merge_segments(
        segments_with_sep, chunk_size, chunk_overlap, separators
    )

    return chunks


def _merge_segments(
    segments: list[str],
    chunk_size: int,
    chunk_overlap: int,
    separators: list[str],
) -> list[str]:
    """Merge small segments into chunks of appropriate size.

    Segments that are individually too large are recursively split using
    the remaining separators.
    """
    max_chunk_size = chunk_size + 100
    remaining_separators = separators[1:] if len(separators) > 1 else []

    chunks: list[str] = []
    current_chunk_parts: list[str] = []
    current_token_count = 0

    for segment in segments:
        segment_stripped = segment.strip()
        if not segment_stripped:
            continue

        segment_tokens = count_tokens(segment)

        # If a single segment exceeds max chunk size, split it further
        if segment_tokens > max_chunk_size:
            # First, finalize any current chunk in progress
            if current_chunk_parts:
                chunk_text = "".join(current_chunk_parts).strip()
                if chunk_text:
                    chunks.append(chunk_text)
                current_chunk_parts = []
                current_token_count = 0

            # Recursively split the oversized segment
            if remaining_separators:
                sub_chunks = _recursive_split(
                    segment, chunk_size, chunk_overlap, remaining_separators
                )
            else:
                sub_chunks = _force_split_by_tokens(
                    segment, chunk_size, chunk_overlap
                )
            chunks.extend(sub_chunks)
            continue

        # Check if adding this segment would exceed max chunk size
        if current_token_count + segment_tokens > max_chunk_size:
            # Finalize the current chunk
            chunk_text = "".join(current_chunk_parts).strip()
            if chunk_text:
                chunks.append(chunk_text)

            # Start new chunk with overlap from the end of the previous chunk
            overlap_parts = _get_overlap_parts(
                current_chunk_parts, chunk_overlap
            )
            current_chunk_parts = overlap_parts + [segment]
            current_token_count = sum(
                count_tokens(p) for p in current_chunk_parts
            )
        else:
            current_chunk_parts.append(segment)
            current_token_count += segment_tokens

    # Don't forget the last chunk
    if current_chunk_parts:
        chunk_text = "".join(current_chunk_parts).strip()
        if chunk_text:
            chunks.append(chunk_text)

    return chunks


def _get_overlap_parts(parts: list[str], overlap_tokens: int) -> list[str]:
    """Get trailing parts from the current chunk to create overlap.

    Returns enough trailing parts to approximate the desired overlap token count.
    """
    if not parts or overlap_tokens <= 0:
        return []

    overlap_parts: list[str] = []
    token_count = 0

    for part in reversed(parts):
        part_tokens = count_tokens(part)
        if token_count + part_tokens > overlap_tokens and overlap_parts:
            break
        overlap_parts.insert(0, part)
        token_count += part_tokens
        if token_count >= overlap_tokens:
            break

    return overlap_parts


def _force_split_by_tokens(
    text: str, chunk_size: int, chunk_overlap: int
) -> list[str]:
    """Force-split text by word boundaries when no separator works.

    Used as a last resort when text has no natural break points.
    """
    words = text.split()
    if not words:
        return []

    chunks: list[str] = []
    start = 0

    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunk = " ".join(words[start:end])
        chunks.append(chunk)

        if end >= len(words):
            break

        # Move forward by chunk_size - overlap
        start += chunk_size - chunk_overlap

    return chunks


def _enforce_minimum_size(
    chunks: list[str], min_size: int, max_size: int
) -> list[str]:
    """Merge undersized chunks with their neighbors to enforce minimum size.

    The last chunk is exempt from the minimum size requirement since
    remaining text at the end of a document may naturally be smaller.
    """
    if len(chunks) <= 1:
        return chunks

    result: list[str] = []
    i = 0

    while i < len(chunks):
        current = chunks[i]
        current_tokens = count_tokens(current)

        # Last chunk is exempt from minimum size
        if i == len(chunks) - 1:
            result.append(current)
            break

        # If chunk is too small, merge with the next chunk
        if current_tokens < min_size and i + 1 < len(chunks):
            merged = current + " " + chunks[i + 1]
            merged_tokens = count_tokens(merged)

            if merged_tokens <= max_size:
                # Replace both with the merged version
                chunks[i + 1] = merged
                i += 1
                continue
            else:
                # Can't merge without exceeding max — keep as-is
                result.append(current)
                i += 1
        else:
            result.append(current)
            i += 1

    return result
