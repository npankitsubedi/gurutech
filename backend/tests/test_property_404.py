"""Property-based test: Non-Existent Resource Returns 404.

**Validates: Requirements 4.7**

Property 6: For any randomly generated UUID that does not exist in the database,
a GET request for that resource SHALL return a 404 status code with a descriptive
error message.
"""

from hypothesis import given, settings
from hypothesis import strategies as st
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base, get_db

# Import all models so they register with Base.metadata
from app.models import Blog, Review, Project, Image  # noqa: F401
from app.main import app

# Use shared-cache in-memory SQLite so all connections see the same database
_SQLALCHEMY_TEST_URL = "sqlite:///file:test_404_db?mode=memory&cache=shared&uri=true"
_engine = create_engine(_SQLALCHEMY_TEST_URL, connect_args={"check_same_thread": False})
Base.metadata.create_all(bind=_engine)
_TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=_engine)


def _override_get_db():
    db = _TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = _override_get_db
_client = TestClient(app)


@given(resource_uuid=st.uuids())
@settings(max_examples=50)
def test_nonexistent_blog_returns_404(resource_uuid):
    """Any random UUID not in the database should return 404 for blogs."""
    response = _client.get(f"/blogs/{resource_uuid}")
    assert response.status_code == 404, (
        f"Expected 404 for non-existent blog UUID {resource_uuid}, "
        f"got {response.status_code}"
    )
    body = response.json()
    assert "detail" in body, "Response should contain a 'detail' field"
    assert "not found" in body["detail"].lower(), (
        f"Error message should contain 'not found', got: {body['detail']}"
    )


@given(resource_uuid=st.uuids())
@settings(max_examples=50)
def test_nonexistent_review_returns_404(resource_uuid):
    """Any random UUID not in the database should return 404 for reviews."""
    response = _client.get(f"/reviews/{resource_uuid}")
    assert response.status_code == 404, (
        f"Expected 404 for non-existent review UUID {resource_uuid}, "
        f"got {response.status_code}"
    )
    body = response.json()
    assert "detail" in body, "Response should contain a 'detail' field"
    assert "not found" in body["detail"].lower(), (
        f"Error message should contain 'not found', got: {body['detail']}"
    )


@given(resource_uuid=st.uuids())
@settings(max_examples=50)
def test_nonexistent_project_returns_404(resource_uuid):
    """Any random UUID not in the database should return 404 for projects."""
    response = _client.get(f"/projects/{resource_uuid}")
    assert response.status_code == 404, (
        f"Expected 404 for non-existent project UUID {resource_uuid}, "
        f"got {response.status_code}"
    )
    body = response.json()
    assert "detail" in body, "Response should contain a 'detail' field"
    assert "not found" in body["detail"].lower(), (
        f"Error message should contain 'not found', got: {body['detail']}"
    )


@given(resource_uuid=st.uuids())
@settings(max_examples=50)
def test_nonexistent_image_returns_404(resource_uuid):
    """Any random UUID not in the database should return 404 for images."""
    response = _client.get(f"/images/{resource_uuid}")
    assert response.status_code == 404, (
        f"Expected 404 for non-existent image UUID {resource_uuid}, "
        f"got {response.status_code}"
    )
    body = response.json()
    assert "detail" in body, "Response should contain a 'detail' field"
    assert "not found" in body["detail"].lower(), (
        f"Error message should contain 'not found', got: {body['detail']}"
    )
