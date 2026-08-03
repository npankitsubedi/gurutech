"""Property-based test for image upload round-trip.

**Validates: Requirements 4.4**

Property 5: Image Upload Round-Trip
For any valid image file (JPEG, PNG, WebP, or GIF under 10MB), uploading via the
CRUD module and then reading the file from disk SHALL return identical binary content.
"""

import tempfile
from io import BytesIO
from unittest.mock import MagicMock

from hypothesis import given, settings
from hypothesis import strategies as st
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.crud import image as image_crud
from app.database import Base


# --- Strategies ---

# Valid image content types
VALID_CONTENT_TYPES = ["image/jpeg", "image/png", "image/webp", "image/gif"]

content_type_strategy = st.sampled_from(VALID_CONTENT_TYPES)

# Binary content limited to max 100KB to avoid memory pressure
image_content_strategy = st.binary(min_size=1, max_size=100 * 1024)

# Valid filenames with appropriate extensions
EXTENSIONS_BY_TYPE = {
    "image/jpeg": [".jpg", ".jpeg"],
    "image/png": [".png"],
    "image/webp": [".webp"],
    "image/gif": [".gif"],
}


@st.composite
def image_filename_strategy(draw, content_type):
    """Generate a valid filename for the given content type."""
    extensions = EXTENSIONS_BY_TYPE[content_type]
    ext = draw(st.sampled_from(extensions))
    # Generate a simple alphanumeric base name
    base = draw(st.text(
        alphabet=st.characters(whitelist_categories=("Ll", "Lu", "Nd")),
        min_size=1,
        max_size=20,
    ))
    return f"{base}{ext}"


@st.composite
def valid_image_upload(draw):
    """Generate a valid image upload tuple: (content, filename, content_type)."""
    content_type = draw(content_type_strategy)
    content = draw(image_content_strategy)
    filename = draw(image_filename_strategy(content_type))
    return content, filename, content_type


# --- Property Test ---


@settings(max_examples=50)
@given(data=valid_image_upload())
def test_image_upload_roundtrip(data):
    """Property 5: Image Upload Round-Trip

    **Validates: Requirements 4.4**

    For any valid image file (JPEG, PNG, WebP, or GIF under 10MB), uploading via
    the CRUD module and then reading the file from disk SHALL return identical
    binary content.
    """
    content, filename, content_type = data

    # Create in-memory SQLite database for each test iteration
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = TestingSessionLocal()

    try:
        # Use a temporary directory for image storage
        with tempfile.TemporaryDirectory() as tmp_dir:
            storage_path = tmp_dir

            # Create a mock UploadFile with the generated content
            mock_file = MagicMock()
            mock_file.filename = filename
            mock_file.content_type = content_type
            mock_file.file = BytesIO(content)

            # Upload via CRUD module
            result = image_crud.upload(session, mock_file, storage_path)

            # Verify the DB record was created
            assert result.id is not None
            assert result.filename == filename
            assert result.content_type == content_type
            assert result.size_bytes == len(content)

            # Read the file back from disk
            with open(result.file_path, "rb") as f:
                read_back = f.read()

            # Assert binary content is identical
            assert read_back == content, (
                f"Round-trip failed: uploaded {len(content)} bytes "
                f"but read back {len(read_back)} bytes"
            )
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)
        engine.dispose()
