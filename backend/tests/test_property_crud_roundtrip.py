"""Property-based test for content CRUD round-trip.

**Property 4: Content CRUD Round-Trip**
**Validates: Requirements 4.1, 4.2, 4.3**

For any valid blog, review, or project data, creating the resource via the CRUD
module and then reading it back SHALL return data equivalent to the original input
(with server-generated fields like id and timestamps added).
"""
import json
from contextlib import contextmanager

from hypothesis import given, settings
from hypothesis import strategies as st
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base
from app.crud import blog as blog_crud
from app.crud import review as review_crud
from app.crud import project as project_crud
from app.schemas.blog import BlogCreate
from app.schemas.review import ReviewCreate
from app.schemas.project import ProjectCreate


@contextmanager
def create_db_session():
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
        engine.dispose()


# --- Strategies ---

# Slug strategy: lowercase alphanumeric with hyphens, no leading/trailing hyphens,
# no consecutive hyphens
slug_segment = st.from_regex(r"[a-z0-9]{1,10}", fullmatch=True)
slug_strategy = st.lists(slug_segment, min_size=1, max_size=5).map(lambda parts: "-".join(parts))

# Blog strategy
blog_strategy = st.builds(
    BlogCreate,
    title=st.text(min_size=1, max_size=100, alphabet=st.characters(whitelist_categories=("L", "N", "P", "Z"))),
    slug=slug_strategy,
    content=st.text(min_size=1, max_size=500, alphabet=st.characters(whitelist_categories=("L", "N", "P", "Z"))),
    author=st.text(min_size=1, max_size=50, alphabet=st.characters(whitelist_categories=("L", "N", "Z"))),
)

# Review strategy
review_strategy = st.builds(
    ReviewCreate,
    reviewer_name=st.text(min_size=1, max_size=50, alphabet=st.characters(whitelist_categories=("L", "N", "Z"))),
    company=st.one_of(
        st.none(),
        st.text(min_size=1, max_size=100, alphabet=st.characters(whitelist_categories=("L", "N", "Z"))),
    ),
    content=st.text(min_size=1, max_size=500, alphabet=st.characters(whitelist_categories=("L", "N", "P", "Z"))),
    rating=st.integers(min_value=1, max_value=5),
)

# Project strategy
technology_strategy = st.lists(
    st.text(min_size=1, max_size=30, alphabet=st.characters(whitelist_categories=("L", "N"))),
    min_size=0,
    max_size=5,
)
image_id_strategy = st.lists(
    st.text(min_size=1, max_size=30, alphabet=st.characters(whitelist_categories=("L", "N"))),
    min_size=0,
    max_size=5,
)

project_strategy = st.builds(
    ProjectCreate,
    title=st.text(min_size=1, max_size=100, alphabet=st.characters(whitelist_categories=("L", "N", "P", "Z"))),
    slug=slug_strategy,
    description=st.text(min_size=1, max_size=500, alphabet=st.characters(whitelist_categories=("L", "N", "P", "Z"))),
    client=st.one_of(
        st.none(),
        st.text(min_size=1, max_size=50, alphabet=st.characters(whitelist_categories=("L", "N", "Z"))),
    ),
    sector=st.one_of(
        st.none(),
        st.text(min_size=1, max_size=50, alphabet=st.characters(whitelist_categories=("L", "N", "Z"))),
    ),
    technologies=technology_strategy,
    images=image_id_strategy,
)


# --- Property Tests ---


class TestCRUDRoundTrip:
    """Property 4: Content CRUD Round-Trip.

    Validates: Requirements 4.1, 4.2, 4.3
    """

    @settings(max_examples=50)
    @given(data=blog_strategy)
    def test_blog_round_trip(self, data: BlogCreate):
        """For any valid blog data, create + read returns equivalent data."""
        with create_db_session() as db_session:
            # Create the blog
            created = blog_crud.create(db_session, data)

            # Read it back by ID
            retrieved = blog_crud.get_by_id(db_session, created.id)

            # Assert the read data matches the input
            assert retrieved is not None
            assert retrieved.title == data.title
            assert retrieved.slug == data.slug
            assert retrieved.content == data.content
            assert retrieved.author == data.author

            # Server-generated fields should exist
            assert retrieved.id is not None
            assert retrieved.published_at is not None
            assert retrieved.updated_at is not None

    @settings(max_examples=50)
    @given(data=review_strategy)
    def test_review_round_trip(self, data: ReviewCreate):
        """For any valid review data, create + read returns equivalent data."""
        with create_db_session() as db_session:
            # Create the review
            created = review_crud.create(db_session, data)

            # Read it back by ID
            retrieved = review_crud.get_by_id(db_session, created.id)

            # Assert the read data matches the input
            assert retrieved is not None
            assert retrieved.reviewer_name == data.reviewer_name
            assert retrieved.company == data.company
            assert retrieved.content == data.content
            assert retrieved.rating == data.rating

            # Server-generated fields should exist
            assert retrieved.id is not None
            assert retrieved.created_at is not None

    @settings(max_examples=50)
    @given(data=project_strategy)
    def test_project_round_trip(self, data: ProjectCreate):
        """For any valid project data, create + read returns equivalent data."""
        with create_db_session() as db_session:
            # Create the project
            created = project_crud.create(db_session, data)

            # Read it back by ID
            retrieved = project_crud.get_by_id(db_session, created.id)

            # Assert the read data matches the input
            assert retrieved is not None
            assert retrieved.title == data.title
            assert retrieved.slug == data.slug
            assert retrieved.description == data.description
            assert retrieved.client == data.client
            assert retrieved.sector == data.sector

            # Technologies and images are stored as JSON text in the DB
            assert json.loads(retrieved.technologies) == data.technologies
            assert json.loads(retrieved.images) == data.images

            # Server-generated fields should exist
            assert retrieved.id is not None
            assert retrieved.created_at is not None
            assert retrieved.updated_at is not None
