"""Integration tests for inter-module communication.

Tests the communication contracts between services:
1. API Gateway → Backend proxy (full CRUD cycle for blogs)
2. API Gateway → Chatbot proxy (chat message + handoff)
3. API contact handoff endpoint email delivery

These are mock-based integration tests that verify the communication contracts
between services without requiring all services to be running.

Requirements: 8.1, 8.2, 8.3, 8.4, 8.5
"""

import pytest
import httpx
from unittest.mock import AsyncMock, patch, MagicMock
from fastapi.testclient import TestClient
from datetime import datetime

from app.main import app


# ============================================================
# Test 1: API Gateway → Backend proxy (full CRUD cycle)
# ============================================================


class TestAPIGatewayToBackendProxy:
    """Test full CRUD cycle through API Gateway to mocked Backend service.

    Verifies that all blog CRUD operations are correctly forwarded
    from the API Gateway to the Backend service.
    """

    @pytest.fixture
    def client(self):
        return TestClient(app)

    @pytest.fixture
    def sample_blog_data(self):
        return {
            "title": "Integration Test Blog",
            "content": "This is a test blog post for integration testing.",
            "author": "Test Author",
            "tags": ["test", "integration"],
        }

    @pytest.fixture
    def sample_blog_response(self, sample_blog_data):
        return {
            "id": "blog-uuid-001",
            "title": sample_blog_data["title"],
            "content": sample_blog_data["content"],
            "author": sample_blog_data["author"],
            "tags": sample_blog_data["tags"],
            "created_at": "2024-01-15T10:00:00",
            "updated_at": None,
        }

    def test_create_blog_forwards_to_backend(
        self, client, sample_blog_data, sample_blog_response
    ):
        """POST /api/v1/blogs creates a blog via Backend service."""
        mock_response = httpx.Response(200, json=sample_blog_response)

        with patch(
            "httpx.AsyncClient.request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ) as mock_req:
            response = client.post("/api/v1/blogs/", json=sample_blog_data)

        assert response.status_code == 201
        data = response.json()
        assert data["id"] == "blog-uuid-001"
        assert data["title"] == sample_blog_data["title"]
        assert data["content"] == sample_blog_data["content"]
        assert data["author"] == sample_blog_data["author"]

        # Verify the request was forwarded to the backend
        call_args = mock_req.call_args
        assert "POST" in call_args[0] or call_args[0][0] == "POST"
        assert "/blogs/" in str(call_args[0][1])

    def test_read_blog_by_id_forwards_to_backend(
        self, client, sample_blog_response
    ):
        """GET /api/v1/blogs/{id} reads a blog from Backend service."""
        blog_id = "blog-uuid-001"
        mock_response = httpx.Response(200, json=sample_blog_response)

        with patch(
            "httpx.AsyncClient.request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ) as mock_req:
            response = client.get(f"/api/v1/blogs/{blog_id}")

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == blog_id
        assert data["title"] == "Integration Test Blog"

        # Verify the request targeted the correct backend path
        call_args = mock_req.call_args
        assert f"/blogs/{blog_id}" in str(call_args[0][1])

    def test_update_blog_forwards_to_backend(
        self, client, sample_blog_response
    ):
        """PUT /api/v1/blogs/{id} updates a blog via Backend service."""
        blog_id = "blog-uuid-001"
        update_data = {"title": "Updated Title", "content": "Updated content."}
        updated_response = {
            **sample_blog_response,
            "title": "Updated Title",
            "content": "Updated content.",
            "updated_at": "2024-01-16T12:00:00",
        }
        mock_response = httpx.Response(200, json=updated_response)

        with patch(
            "httpx.AsyncClient.request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ) as mock_req:
            response = client.put(
                f"/api/v1/blogs/{blog_id}", json=update_data
            )

        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated Title"
        assert data["content"] == "Updated content."

        # Verify PUT was forwarded to the correct backend path
        call_args = mock_req.call_args
        assert "PUT" in call_args[0] or call_args[0][0] == "PUT"
        assert f"/blogs/{blog_id}" in str(call_args[0][1])

    def test_delete_blog_forwards_to_backend(self, client):
        """DELETE /api/v1/blogs/{id} deletes a blog via Backend service."""
        blog_id = "blog-uuid-001"
        mock_response = httpx.Response(200, json=None)

        with patch(
            "httpx.AsyncClient.request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ) as mock_req:
            response = client.delete(f"/api/v1/blogs/{blog_id}")

        assert response.status_code == 204

        # Verify DELETE was forwarded to the correct backend path
        call_args = mock_req.call_args
        assert "DELETE" in call_args[0] or call_args[0][0] == "DELETE"
        assert f"/blogs/{blog_id}" in str(call_args[0][1])

    def test_list_blogs_forwards_to_backend(self, client, sample_blog_response):
        """GET /api/v1/blogs lists blogs from Backend service."""
        mock_response = httpx.Response(200, json=[sample_blog_response])

        with patch(
            "httpx.AsyncClient.request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ) as mock_req:
            response = client.get("/api/v1/blogs/")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 1
        assert data[0]["id"] == "blog-uuid-001"

    def test_full_crud_cycle(self, client, sample_blog_data, sample_blog_response):
        """Full CRUD cycle: create, read, update, delete — all forwarded correctly."""
        blog_id = "blog-uuid-001"

        # CREATE
        create_response = httpx.Response(200, json=sample_blog_response)
        with patch(
            "httpx.AsyncClient.request",
            new_callable=AsyncMock,
            return_value=create_response,
        ):
            resp = client.post("/api/v1/blogs/", json=sample_blog_data)
        assert resp.status_code == 201
        assert resp.json()["id"] == blog_id

        # READ
        read_response = httpx.Response(200, json=sample_blog_response)
        with patch(
            "httpx.AsyncClient.request",
            new_callable=AsyncMock,
            return_value=read_response,
        ):
            resp = client.get(f"/api/v1/blogs/{blog_id}")
        assert resp.status_code == 200
        assert resp.json()["title"] == sample_blog_data["title"]

        # UPDATE
        updated_blog = {
            **sample_blog_response,
            "title": "Updated Blog Title",
            "updated_at": "2024-01-16T12:00:00",
        }
        update_response = httpx.Response(200, json=updated_blog)
        with patch(
            "httpx.AsyncClient.request",
            new_callable=AsyncMock,
            return_value=update_response,
        ):
            resp = client.put(
                f"/api/v1/blogs/{blog_id}",
                json={"title": "Updated Blog Title"},
            )
        assert resp.status_code == 200
        assert resp.json()["title"] == "Updated Blog Title"

        # DELETE
        delete_response = httpx.Response(200, json=None)
        with patch(
            "httpx.AsyncClient.request",
            new_callable=AsyncMock,
            return_value=delete_response,
        ):
            resp = client.delete(f"/api/v1/blogs/{blog_id}")
        assert resp.status_code == 204

    def test_backend_unavailable_returns_503(self, client, sample_blog_data):
        """When Backend is unreachable, API Gateway returns 503."""
        with patch(
            "httpx.AsyncClient.request",
            new_callable=AsyncMock,
            side_effect=httpx.ConnectError("Connection refused"),
        ):
            response = client.post("/api/v1/blogs/", json=sample_blog_data)

        assert response.status_code == 503

    def test_backend_5xx_returns_502(self, client):
        """When Backend returns 5xx, API Gateway returns 502."""
        mock_response = httpx.Response(
            500, json={"detail": "Internal server error"}
        )
        with patch(
            "httpx.AsyncClient.request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ):
            response = client.get("/api/v1/blogs/some-id")

        assert response.status_code == 502


# ============================================================
# Test 2: API Gateway → Chatbot proxy (chat + handoff)
# ============================================================


class TestAPIGatewayToChatbotProxy:
    """Test chat proxying from API Gateway to mocked Chatbot service.

    Verifies that chat messages, session IDs, and history are correctly
    forwarded to the Chatbot service and responses returned to the client.
    """

    @pytest.fixture
    def client(self):
        return TestClient(app)

    def test_chat_message_forwarded_to_chatbot(self, client):
        """POST /api/v1/chat forwards message to Chatbot and returns response."""
        chat_request = {
            "message": "What services does Guru offer?",
            "session_id": "session-abc-123",
            "history": [],
        }
        chatbot_response = {
            "response": "Guru offers AI, IoT, and custom development services.",
            "handoff_active": False,
            "error": False,
        }
        mock_response = httpx.Response(200, json=chatbot_response)

        with patch(
            "httpx.AsyncClient.request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ) as mock_req:
            response = client.post("/api/v1/chat/", json=chat_request)

        assert response.status_code == 200
        data = response.json()
        assert data["response"] == chatbot_response["response"]
        assert data["handoff_active"] is False
        assert data["error"] is False

        # Verify payload forwarded correctly
        call_args = mock_req.call_args
        sent_json = call_args[1]["json"]
        assert sent_json["message"] == "What services does Guru offer?"
        assert sent_json["session_id"] == "session-abc-123"
        assert sent_json["history"] == []

    def test_chat_with_history_forwarded_correctly(self, client):
        """Chat with conversation history forwards all fields to Chatbot."""
        chat_request = {
            "message": "Tell me more about AI services",
            "session_id": "session-xyz-456",
            "history": [
                {"role": "user", "content": "What do you offer?"},
                {"role": "assistant", "content": "We offer AI, IoT, and more."},
            ],
        }
        chatbot_response = {
            "response": "Our AI services include strategy, ML models, and NLP.",
            "handoff_active": False,
            "error": False,
        }
        mock_response = httpx.Response(200, json=chatbot_response)

        with patch(
            "httpx.AsyncClient.request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ) as mock_req:
            response = client.post("/api/v1/chat/", json=chat_request)

        assert response.status_code == 200
        data = response.json()
        assert data["response"] == chatbot_response["response"]

        # Verify history was forwarded
        call_args = mock_req.call_args
        sent_json = call_args[1]["json"]
        assert sent_json["message"] == "Tell me more about AI services"
        assert sent_json["session_id"] == "session-xyz-456"
        assert len(sent_json["history"]) == 2
        assert sent_json["history"][0]["role"] == "user"
        assert sent_json["history"][1]["role"] == "assistant"

    def test_chat_handoff_response_forwarded(self, client):
        """Chatbot handoff offer response is forwarded to client."""
        chat_request = {
            "message": "What is quantum computing?",
            "session_id": "session-handoff-1",
            "history": [],
        }
        chatbot_response = {
            "response": (
                "I am incompetent to answer that, but I can connect you to "
                "the customer service people at Guru. Would you like me to do that?"
            ),
            "handoff_active": True,
            "error": False,
        }
        mock_response = httpx.Response(200, json=chatbot_response)

        with patch(
            "httpx.AsyncClient.request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ):
            response = client.post("/api/v1/chat/", json=chat_request)

        assert response.status_code == 200
        data = response.json()
        assert data["handoff_active"] is True
        assert "incompetent to answer" in data["response"]

    def test_chat_handoff_email_sent_and_payload_hidden(self, client):
        """API sends completed handoffs and keeps their contact data private."""
        chat_request = {
            "message": "john@example.com",
            "session_id": "session-handoff-complete",
            "history": [],
        }
        handoff_payload = {
            "name": "John Doe",
            "phone": "+1-555-0123",
            "email": "john@example.com",
            "original_question": "What is quantum computing?",
            "session_id": "session-handoff-complete",
        }
        chatbot_response = {
            "response": "Your contact details are being forwarded to customer service.",
            "handoff_active": False,
            "error": False,
            "handoff_payload": handoff_payload,
        }
        mock_response = httpx.Response(200, json=chatbot_response)

        with (
            patch(
                "httpx.AsyncClient.request",
                new_callable=AsyncMock,
                return_value=mock_response,
            ),
            patch("app.routers.chat.send_handoff_email") as mock_send,
        ):
            response = client.post("/api/v1/chat/", json=chat_request)

        assert response.status_code == 200
        data = response.json()
        assert "handoff_payload" not in data
        assert data["error"] is False
        assert "forwarded to the customer service team" in data["response"]
        mock_send.assert_called_once_with(
            name="John Doe",
            phone="+1-555-0123",
            email="john@example.com",
            original_question="What is quantum computing?",
        )

    def test_chat_handoff_email_failure_is_reported_to_client(self, client):
        """Email errors produce a clear chat response without leaking payload."""
        from app.middleware.error_handler import APIError

        chat_request = {
            "message": "john@example.com",
            "session_id": "session-handoff-failure",
            "history": [],
        }
        chatbot_response = {
            "response": "Your contact details are being forwarded to customer service.",
            "handoff_active": False,
            "error": False,
            "handoff_payload": {
                "name": "John Doe",
                "phone": "+1-555-0123",
                "email": "john@example.com",
                "original_question": "What is quantum computing?",
                "session_id": "session-handoff-failure",
            },
        }
        mock_response = httpx.Response(200, json=chatbot_response)

        with (
            patch(
                "httpx.AsyncClient.request",
                new_callable=AsyncMock,
                return_value=mock_response,
            ),
            patch(
                "app.routers.chat.send_handoff_email",
                side_effect=APIError(500, "Failed to send email"),
            ),
        ):
            response = client.post("/api/v1/chat/", json=chat_request)

        assert response.status_code == 200
        data = response.json()
        assert data["error"] is True
        assert "unable to forward" in data["response"]
        assert "handoff_payload" not in data

    def test_chatbot_unavailable_returns_503(self, client):
        """When Chatbot is unreachable, API Gateway returns 503."""
        chat_request = {
            "message": "Hello",
            "session_id": "session-err",
            "history": [],
        }

        with patch(
            "httpx.AsyncClient.request",
            new_callable=AsyncMock,
            side_effect=httpx.ConnectError("Connection refused"),
        ):
            response = client.post("/api/v1/chat/", json=chat_request)

        assert response.status_code == 503

    def test_chatbot_5xx_returns_502(self, client):
        """When Chatbot returns 5xx, API Gateway returns 502."""
        chat_request = {
            "message": "Hello",
            "session_id": "session-500",
            "history": [],
        }
        mock_response = httpx.Response(
            500, json={"detail": "Internal error"}
        )

        with patch(
            "httpx.AsyncClient.request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ):
            response = client.post("/api/v1/chat/", json=chat_request)

        assert response.status_code == 502


# ============================================================
# Test 3: Contact handoff endpoint
# ============================================================


class TestContactHandoffEndpoint:
    """Test validation and email delivery for the contact handoff endpoint."""

    @pytest.fixture
    def client(self):
        return TestClient(app)

    def test_handoff_email_endpoint_receives_correct_payload(self, client):
        """POST /api/v1/contact/handoff processes a valid handoff payload."""
        handoff_payload = {
            "name": "John Doe",
            "phone": "+1-555-0123",
            "email": "john@example.com",
            "original_question": "What is quantum computing?",
            "session_id": "handoff-test-session",
        }

        # Mock the SMTP email sending so we don't need a real SMTP server
        with patch(
            "app.services.email.send_email"
        ) as mock_send:
            response = client.post(
                "/api/v1/contact/handoff", json=handoff_payload
            )

        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "sent" in data["message"].lower()

        # Verify email was called with correct handoff details
        mock_send.assert_called_once()
        call_args = mock_send.call_args
        # The email body should contain the contact details
        email_body = call_args[1]["body"] if "body" in call_args[1] else call_args[0][2]
        assert "John Doe" in email_body
        assert "+1-555-0123" in email_body
        assert "john@example.com" in email_body
        assert "What is quantum computing?" in email_body

    def test_handoff_email_validates_payload_fields(self, client):
        """POST /api/v1/contact/handoff rejects invalid payloads."""
        # Missing required fields
        invalid_payload = {
            "name": "John Doe",
            # Missing phone, email, original_question, session_id
        }

        response = client.post(
            "/api/v1/contact/handoff", json=invalid_payload
        )

        assert response.status_code == 422

    def test_handoff_email_validates_phone_format(self, client):
        """POST /api/v1/contact/handoff rejects invalid phone format."""
        invalid_payload = {
            "name": "John Doe",
            "phone": "not a phone!!!",
            "email": "john@example.com",
            "original_question": "Test question",
            "session_id": "test-session",
        }

        response = client.post(
            "/api/v1/contact/handoff", json=invalid_payload
        )

        assert response.status_code == 422

    def test_handoff_email_validates_email_format(self, client):
        """POST /api/v1/contact/handoff rejects invalid email format."""
        invalid_payload = {
            "name": "John Doe",
            "phone": "+1-555-0123",
            "email": "not-an-email",
            "original_question": "Test question",
            "session_id": "test-session",
        }

        response = client.post(
            "/api/v1/contact/handoff", json=invalid_payload
        )

        assert response.status_code == 422

    def test_handoff_email_smtp_failure_returns_500(self, client):
        """When SMTP fails, handoff endpoint returns 500 error."""
        from app.middleware.error_handler import APIError

        handoff_payload = {
            "name": "Jane Smith",
            "phone": "555-9876",
            "email": "jane@example.com",
            "original_question": "Out of scope question",
            "session_id": "handoff-fail-session",
        }

        with patch(
            "app.routers.contact.send_handoff_email",
            side_effect=APIError(500, "Failed to send email"),
        ):
            response = client.post(
                "/api/v1/contact/handoff", json=handoff_payload
            )

        # Should return 500 due to email send failure
        assert response.status_code == 500

    def test_handoff_endpoint_processes_valid_payload(self, client):
        """Process a valid handoff payload and include its details in the email."""
        handoff_payload = {
            "name": "Alice Wong",
            "phone": "(02) 9876 5432",
            "email": "alice@tech.io",
            "original_question": "Can you help with blockchain development?",
            "session_id": "payload-structure-session",
        }

        with patch("app.services.email.send_email") as mock_send:
            response = client.post(
                "/api/v1/contact/handoff", json=handoff_payload
            )

        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True

        # Verify all contact fields were included in the email
        mock_send.assert_called_once()
        call_kwargs = mock_send.call_args
        email_body = call_kwargs[1]["body"] if "body" in call_kwargs[1] else call_kwargs[0][2]
        assert "Alice Wong" in email_body
        assert "(02) 9876 5432" in email_body
        assert "alice@tech.io" in email_body
        assert "Can you help with blockchain development?" in email_body

    def test_handoff_payload_all_valid_phone_formats(self, client):
        """Test that various valid phone formats are accepted (per contract)."""
        valid_phones = [
            "+1-555-0123",
            "555-9876",
            "+44 20 7946 0958",
            "(02) 9876 5432",
            "1234567890",
            "+61 2 9876 5432",
        ]

        for phone in valid_phones:
            payload = {
                "name": "Test User",
                "phone": phone,
                "email": "test@example.com",
                "original_question": "Test question",
                "session_id": "test-session",
            }

            with patch("app.services.email.send_email"):
                response = client.post(
                    "/api/v1/contact/handoff", json=payload
                )

            assert response.status_code == 200, (
                f"Phone format '{phone}' should be valid but got {response.status_code}"
            )
