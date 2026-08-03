"""Unit tests for backend CRUD operations."""
import os
import tempfile
from io import BytesIO
from unittest.mock import MagicMock

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base
from app.crud import blog, review, project, image
from app.schemas.blog import BlogCreate, BlogUpdate
from app.schemas.review import ReviewCreate, ReviewUpdate
from app.schemas.project import ProjectCreate, ProjectUpdate


@pytest.fixture
def db_session():
    """Create an in-memory SQLite database session for testing."""
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture
def tmp_storage(tmp_path):
    """Create a temporary storage directory for image tests."""
    return str(tmp_path / "images")


# --- Blog CRUD Tests ---


class TestBlogCRUD:
    def test_create_blog(self, db_session):
        data = BlogCreate(
            title="Test Blog",
            slug="test-blog",
            content="Hello world content.",
            author="John Doe",
        )
        result = blog.create(db_session, data)
        assert result.id is not None
        assert result.title == "Test Blog"
        assert result.slug == "test-blog"
        assert result.content == "Hello world content."
        assert result.author == "John Doe"
        assert result.published_at is not None
        assert result.updated_at is not None

    def test_get_by_id(self, db_session):
        data = BlogCreate(title="Blog", slug="blog-1", content="Content", author="Author")
        created = blog.create(db_session, data)
        found = blog.get_by_id(db_session, created.id)
        assert found is not None
        assert found.id == created.id
        assert found.title == "Blog"

    def test_get_by_id_not_found(self, db_session):
        result = blog.get_by_id(db_session, "nonexistent-uuid")
        assert result is None

    def test_get_by_slug(self, db_session):
        data = BlogCreate(title="Slug Test", slug="slug-test", content="Content", author="A")
        blog.create(db_session, data)
        found = blog.get_by_slug(db_session, "slug-test")
        assert found is not None
        assert found.title == "Slug Test"

    def test_get_by_slug_not_found(self, db_session):
        result = blog.get_by_slug(db_session, "no-such-slug")
        assert result is None

    def test_list_all(self, db_session):
        blog.create(db_session, BlogCreate(title="A", slug="a", content="C", author="X"))
        blog.create(db_session, BlogCreate(title="B", slug="b", content="C", author="X"))
        results = blog.list_all(db_session)
        assert len(results) == 2

    def test_list_all_empty(self, db_session):
        results = blog.list_all(db_session)
        assert results == []

    def test_update(self, db_session):
        data = BlogCreate(title="Original", slug="orig", content="Content", author="A")
        created = blog.create(db_session, data)
        updated = blog.update(db_session, created.id, BlogUpdate(title="Updated"))
        assert updated is not None
        assert updated.title == "Updated"
        assert updated.slug == "orig"  # unchanged

    def test_update_not_found(self, db_session):
        result = blog.update(db_session, "fake-id", BlogUpdate(title="X"))
        assert result is None

    def test_delete(self, db_session):
        data = BlogCreate(title="Del", slug="del", content="Content", author="A")
        created = blog.create(db_session, data)
        assert blog.delete(db_session, created.id) is True
        assert blog.get_by_id(db_session, created.id) is None

    def test_delete_not_found(self, db_session):
        assert blog.delete(db_session, "fake-id") is False


# --- Review CRUD Tests ---


class TestReviewCRUD:
    def test_create_review(self, db_session):
        data = ReviewCreate(
            reviewer_name="Alice",
            company="Acme Inc",
            content="Great service!",
            rating=5,
        )
        result = review.create(db_session, data)
        assert result.id is not None
        assert result.reviewer_name == "Alice"
        assert result.company == "Acme Inc"
        assert result.rating == 5
        assert result.created_at is not None

    def test_get_by_id(self, db_session):
        data = ReviewCreate(reviewer_name="Bob", content="Good", rating=4)
        created = review.create(db_session, data)
        found = review.get_by_id(db_session, created.id)
        assert found is not None
        assert found.reviewer_name == "Bob"

    def test_get_by_id_not_found(self, db_session):
        assert review.get_by_id(db_session, "no-such-id") is None

    def test_list_all(self, db_session):
        review.create(db_session, ReviewCreate(reviewer_name="A", content="X", rating=3))
        review.create(db_session, ReviewCreate(reviewer_name="B", content="Y", rating=4))
        results = review.list_all(db_session)
        assert len(results) == 2

    def test_update(self, db_session):
        data = ReviewCreate(reviewer_name="Carol", content="OK", rating=3)
        created = review.create(db_session, data)
        updated = review.update(db_session, created.id, ReviewUpdate(rating=5))
        assert updated is not None
        assert updated.rating == 5
        assert updated.reviewer_name == "Carol"  # unchanged

    def test_update_not_found(self, db_session):
        assert review.update(db_session, "fake", ReviewUpdate(rating=1)) is None

    def test_delete(self, db_session):
        data = ReviewCreate(reviewer_name="D", content="X", rating=2)
        created = review.create(db_session, data)
        assert review.delete(db_session, created.id) is True
        assert review.get_by_id(db_session, created.id) is None

    def test_delete_not_found(self, db_session):
        assert review.delete(db_session, "fake") is False


# --- Project CRUD Tests ---


class TestProjectCRUD:
    def test_create_project(self, db_session):
        data = ProjectCreate(
            title="AI Platform",
            slug="ai-platform",
            description="An AI platform.",
            client="BigCorp",
            sector="Technology",
            technologies=["Python", "TensorFlow"],
            images=["img-1", "img-2"],
        )
        result = project.create(db_session, data)
        assert result.id is not None
        assert result.title == "AI Platform"
        assert result.slug == "ai-platform"
        assert result.technologies == '["Python", "TensorFlow"]'
        assert result.images == '["img-1", "img-2"]'

    def test_get_by_id(self, db_session):
        data = ProjectCreate(title="P", slug="p", description="D")
        created = project.create(db_session, data)
        found = project.get_by_id(db_session, created.id)
        assert found is not None
        assert found.title == "P"

    def test_get_by_slug(self, db_session):
        data = ProjectCreate(title="Slug Proj", slug="slug-proj", description="D")
        project.create(db_session, data)
        found = project.get_by_slug(db_session, "slug-proj")
        assert found is not None
        assert found.title == "Slug Proj"

    def test_get_by_slug_not_found(self, db_session):
        assert project.get_by_slug(db_session, "nope") is None

    def test_list_all(self, db_session):
        project.create(db_session, ProjectCreate(title="A", slug="a", description="D"))
        project.create(db_session, ProjectCreate(title="B", slug="b", description="D"))
        results = project.list_all(db_session)
        assert len(results) == 2

    def test_update(self, db_session):
        data = ProjectCreate(title="Old", slug="old", description="D")
        created = project.create(db_session, data)
        updated = project.update(
            db_session, created.id, ProjectUpdate(title="New", technologies=["Go"])
        )
        assert updated is not None
        assert updated.title == "New"
        assert updated.technologies == '["Go"]'

    def test_update_not_found(self, db_session):
        assert project.update(db_session, "fake", ProjectUpdate(title="X")) is None

    def test_delete(self, db_session):
        data = ProjectCreate(title="Del", slug="del", description="D")
        created = project.create(db_session, data)
        assert project.delete(db_session, created.id) is True
        assert project.get_by_id(db_session, created.id) is None

    def test_delete_not_found(self, db_session):
        assert project.delete(db_session, "fake") is False


# --- Image CRUD Tests ---


class TestImageCRUD:
    def _make_upload_file(self, content: bytes, filename: str, content_type: str):
        """Create a mock UploadFile-like object for sync operations."""
        mock_file = MagicMock()
        mock_file.filename = filename
        mock_file.content_type = content_type
        mock_file.file = BytesIO(content)
        return mock_file

    def test_upload_image(self, db_session, tmp_storage):
        content = b"\x89PNG\r\n\x1a\n" + b"\x00" * 100  # Fake PNG header
        file = self._make_upload_file(content, "test.png", "image/png")
        result = image.upload(db_session, file, tmp_storage)
        assert result.id is not None
        assert result.filename == "test.png"
        assert result.content_type == "image/png"
        assert result.size_bytes == len(content)
        assert os.path.exists(result.file_path)

    def test_upload_invalid_type(self, db_session, tmp_storage):
        from fastapi import HTTPException

        content = b"not an image"
        file = self._make_upload_file(content, "test.txt", "text/plain")
        with pytest.raises(HTTPException) as exc_info:
            image.upload(db_session, file, tmp_storage)
        assert exc_info.value.status_code == 400
        assert "Unsupported image format" in exc_info.value.detail

    def test_upload_too_large(self, db_session, tmp_storage):
        from fastapi import HTTPException

        # Create content larger than 10MB
        content = b"\x00" * (10 * 1024 * 1024 + 1)
        file = self._make_upload_file(content, "big.png", "image/png")
        with pytest.raises(HTTPException) as exc_info:
            image.upload(db_session, file, tmp_storage)
        assert exc_info.value.status_code == 413

    def test_get_by_id(self, db_session, tmp_storage):
        content = b"\x89PNG" + b"\x00" * 50
        file = self._make_upload_file(content, "pic.png", "image/png")
        created = image.upload(db_session, file, tmp_storage)
        found = image.get_by_id(db_session, created.id)
        assert found is not None
        assert found.id == created.id

    def test_get_by_id_not_found(self, db_session):
        assert image.get_by_id(db_session, "no-such-id") is None

    def test_list_all(self, db_session, tmp_storage):
        for name in ["a.png", "b.jpg"]:
            ct = "image/png" if name.endswith(".png") else "image/jpeg"
            file = self._make_upload_file(b"\x00" * 10, name, ct)
            image.upload(db_session, file, tmp_storage)
        results = image.list_all(db_session)
        assert len(results) == 2

    def test_delete_removes_file_and_record(self, db_session, tmp_storage):
        content = b"\x89PNG" + b"\x00" * 50
        file = self._make_upload_file(content, "del.png", "image/png")
        created = image.upload(db_session, file, tmp_storage)
        file_path = created.file_path
        assert os.path.exists(file_path)

        assert image.delete(db_session, created.id, tmp_storage) is True
        assert not os.path.exists(file_path)
        assert image.get_by_id(db_session, created.id) is None

    def test_delete_not_found(self, db_session, tmp_storage):
        assert image.delete(db_session, "fake-id", tmp_storage) is False

    def test_upload_webp(self, db_session, tmp_storage):
        content = b"RIFF" + b"\x00" * 50  # Fake WebP header
        file = self._make_upload_file(content, "test.webp", "image/webp")
        result = image.upload(db_session, file, tmp_storage)
        assert result.content_type == "image/webp"

    def test_upload_gif(self, db_session, tmp_storage):
        content = b"GIF89a" + b"\x00" * 50  # Fake GIF header
        file = self._make_upload_file(content, "test.gif", "image/gif")
        result = image.upload(db_session, file, tmp_storage)
        assert result.content_type == "image/gif"
