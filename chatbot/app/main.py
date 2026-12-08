"""Chatbot FastAPI application.

Provides endpoints:
- POST /chat — process a chat message through the RAG pipeline
- GET /health — service health check
- POST /admin/reindex — trigger knowledge base re-indexing

The embedding model is NOT loaded at import time. It uses lazy initialization
via the ChatService, which only loads the model on the first request.

The embedding model (all-MiniLM-L6-v2) is pre-trained; we only perform
inference (model.encode()), never training or fine-tuning.

Requirements: 5.5, 8.7
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Header, HTTPException

from app.knowledge.indexer import reindex
from app.config import settings
from app.schemas import ChatRequest, ChatResponse, ReindexResponse
from app.service import ChatService

logger = logging.getLogger(__name__)

# Single shared ChatService instance — uses lazy initialization for the
# embedding model (loaded on first /chat request, not at startup)
_chat_service: ChatService | None = None


def get_chat_service() -> ChatService:
    """Get the shared ChatService instance, creating it if needed.

    The ChatService itself uses lazy loading for the embedding model,
    so instantiation here does NOT load the model.
    """
    global _chat_service
    if _chat_service is None:
        _chat_service = ChatService()
    return _chat_service


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler.

    On startup: initializes the ChatService instance (without loading
    the embedding model — that's deferred to first request).
    On shutdown: any cleanup if needed.

    The lazy load pattern is acceptable for first-request latency.
    Pre-loading could be added here in the future if startup latency
    is preferred over first-request latency.
    """
    # Startup: create the service instance (no model loading yet)
    logger.info("Chatbot service starting up...")
    get_chat_service()
    logger.info("Chatbot service ready (embedding model will load on first request)")

    yield

    # Shutdown: cleanup
    logger.info("Chatbot service shutting down...")


app = FastAPI(
    title="Guru Tech Chatbot",
    version="2.0.0",
    description="RAG-based chatbot with confidence thresholding and human handoff",
    lifespan=lifespan,
)


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    """Process a chat message through the RAG pipeline.

    Accepts a message, session_id, and conversation history.
    Returns a response which may include a handoff offer if
    confidence is below the threshold.

    Args:
        request: ChatRequest with message, session_id, and history.

    Returns:
        ChatResponse with the assistant's response.
    """
    try:
        service = get_chat_service()
        response = await service.process_message(request)
        return response
    except Exception as e:
        logger.error("Error processing chat message: %s", str(e))
        return ChatResponse(
            response="I'm temporarily unable to respond. Please try again shortly or contact us directly.",
            error=True,
        )


@app.get("/health")
async def health_check() -> dict:
    """Health check endpoint.

    Returns service status for monitoring and inter-service health checks.

    Returns:
        Dictionary with status field.
    """
    return {"status": "healthy"}


@app.post("/admin/reindex", response_model=ReindexResponse)
async def admin_reindex(x_admin_token: str | None = Header(default=None)) -> ReindexResponse:
    """Trigger knowledge base re-indexing.

    Re-indexes all source documents: loads content, chunks text,
    generates embeddings, and replaces the vector store contents.

    This endpoint may take some time to complete as it processes
    all source files sequentially.

    Returns:
        ReindexResponse with indexing status and counts.

    Raises:
        HTTPException: 500 if re-indexing fails.
    """
    if not settings.admin_reindex_token or x_admin_token != settings.admin_reindex_token:
        raise HTTPException(status_code=401, detail="Valid admin token required")

    try:
        logger.info("Starting knowledge base re-indexing...")
        result = reindex()

        if result.errors:
            logger.warning(
                "Re-indexing completed with errors: %s", result.errors
            )
            return ReindexResponse(
                status="completed_with_errors",
                documents_indexed=result.documents_loaded,
                chunks_created=result.chunks_created,
            )

        logger.info(
            "Re-indexing completed: %d documents, %d chunks",
            result.documents_loaded,
            result.chunks_created,
        )
        return ReindexResponse(
            status="success",
            documents_indexed=result.documents_loaded,
            chunks_created=result.chunks_created,
        )
    except Exception as e:
        logger.error("Re-indexing failed: %s", str(e))
        raise HTTPException(
            status_code=500,
            detail=f"Re-indexing failed: {str(e)}",
        )
