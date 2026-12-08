"""Tests for chatbot FastAPI application endpoints.

Verifies:
- POST /chat endpoint accepts ChatRequest and returns ChatResponse
- GET /health returns {"status": "healthy"}
- POST /admin/reindex triggers re-indexing and returns ReindexResponse
"""

import sys
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

# Mock sentence_transformers before any app imports to avoid import errors
# when the package isn't installed in the test environment
sys.modules.setdefault("sentence_transformers", MagicMock())

from fastapi.testclient import TestClient

from app.main import app, get_chat_service
from app.config import settings
from app.schemas import ChatResponse


@pytest.fixture(autouse=True)
def reset_chat_service():
    """Reset the global chat service between tests."""
    import app.main as main_module
    main_module._chat_service = None
    settings.admin_reindex_token = "test-admin-token"
    yield
    main_module._chat_service = None
    settings.admin_reindex_token = ""


@pytest.fixture
def client():
    """Create a test client for the FastAPI app."""
    return TestClient(app)


class TestHealthEndpoint:
    """Tests for GET /health."""

    def test_health_returns_healthy(self, client):
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy"}


class TestChatEndpoint:
    """Tests for POST /chat."""

    @patch("app.main.get_chat_service")
    def test_chat_valid_request(self, mock_get_service, client):
        mock_service = MagicMock()
        mock_service.process_message = AsyncMock(
            return_value=ChatResponse(
                response="Hello! How can I help?",
                handoff_active=False,
                error=False,
            )
        )
        mock_get_service.return_value = mock_service

        response = client.post(
            "/chat",
            json={
                "message": "What services do you offer?",
                "session_id": "test-session-123",
                "history": [],
            },
        )

        assert response.status_code == 200
        data = response.json()
        assert data["response"] == "Hello! How can I help?"
        assert data["handoff_active"] is False
        assert data["error"] is False

    def test_chat_invalid_request_empty_message(self, client):
        response = client.post(
            "/chat",
            json={
                "message": "",
                "session_id": "test-session-123",
                "history": [],
            },
        )
        assert response.status_code == 422

    def test_chat_invalid_request_missing_session_id(self, client):
        response = client.post(
            "/chat",
            json={
                "message": "Hello",
                "history": [],
            },
        )
        assert response.status_code == 422

    @patch("app.main.get_chat_service")
    def test_chat_with_history(self, mock_get_service, client):
        mock_service = MagicMock()
        mock_service.process_message = AsyncMock(
            return_value=ChatResponse(
                response="Based on our previous conversation...",
                handoff_active=False,
                error=False,
            )
        )
        mock_get_service.return_value = mock_service

        response = client.post(
            "/chat",
            json={
                "message": "Tell me more",
                "session_id": "test-session-456",
                "history": [
                    {"role": "user", "content": "What do you do?"},
                    {"role": "assistant", "content": "We provide AI services."},
                ],
            },
        )

        assert response.status_code == 200
        data = response.json()
        assert data["error"] is False

    @patch("app.main.get_chat_service")
    def test_chat_error_returns_fallback(self, mock_get_service, client):
        mock_service = MagicMock()
        mock_service.process_message = AsyncMock(side_effect=Exception("Test error"))
        mock_get_service.return_value = mock_service

        response = client.post(
            "/chat",
            json={
                "message": "Hello",
                "session_id": "test-session-789",
                "history": [],
            },
        )

        assert response.status_code == 200
        data = response.json()
        assert data["error"] is True
        assert "temporarily unable to respond" in data["response"]


class TestAdminReindexEndpoint:
    """Tests for POST /admin/reindex."""

    @patch("app.main.reindex")
    def test_reindex_success(self, mock_reindex, client):
        mock_result = MagicMock()
        mock_result.errors = []
        mock_result.documents_loaded = 10
        mock_result.chunks_created = 45
        mock_reindex.return_value = mock_result

        response = client.post("/admin/reindex", headers={"X-Admin-Token": "test-admin-token"})

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "success"
        assert data["documents_indexed"] == 10
        assert data["chunks_created"] == 45

    @patch("app.main.reindex")
    def test_reindex_with_errors(self, mock_reindex, client):
        mock_result = MagicMock()
        mock_result.errors = ["Error processing source1: file not found"]
        mock_result.documents_loaded = 5
        mock_result.chunks_created = 20
        mock_reindex.return_value = mock_result

        response = client.post("/admin/reindex", headers={"X-Admin-Token": "test-admin-token"})

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "completed_with_errors"
        assert data["documents_indexed"] == 5
        assert data["chunks_created"] == 20

    @patch("app.main.reindex")
    def test_reindex_failure_returns_500(self, mock_reindex, client):
        mock_reindex.side_effect = Exception("ChromaDB connection failed")

        response = client.post("/admin/reindex", headers={"X-Admin-Token": "test-admin-token"})

        assert response.status_code == 500
        data = response.json()
        assert "Re-indexing failed" in data["detail"]


class TestGetChatService:
    """Tests for the get_chat_service function."""

    def test_creates_singleton_instance(self):
        import app.main as main_module
        main_module._chat_service = None

        service1 = get_chat_service()
        service2 = get_chat_service()
        assert service1 is service2

    def test_returns_chat_service_instance(self):
        from app.service import ChatService

        service = get_chat_service()
        assert isinstance(service, ChatService)
