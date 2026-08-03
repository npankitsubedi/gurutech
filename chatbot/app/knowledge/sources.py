"""Knowledge source file definitions and metadata.

Defines the source files from the frontend data directory that are used
to build the chatbot's knowledge base, along with metadata for each source.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass
class KnowledgeSource:
    """A knowledge source file with its metadata.

    Attributes:
        file_path: Path to the source file (relative to the project root).
        source_name: Human-readable name for this source.
        section_names: List of content sections expected in this file.
        file_type: Type of the file ('ts' or 'json').
    """

    file_path: str
    source_name: str
    section_names: list[str]
    file_type: str


def get_project_root() -> Path:
    """Get the project root directory (monorepo root).

    The chatbot module is at <root>/chatbot/, so we go two levels up
    from this file: knowledge/ -> app/ -> chatbot/ -> root.
    """
    return Path(__file__).resolve().parent.parent.parent.parent


def get_chatbot_root() -> Path:
    """Get the chatbot module root directory."""
    return Path(__file__).resolve().parent.parent.parent


# Frontend TypeScript data sources
FRONTEND_DATA_SOURCES: list[KnowledgeSource] = [
    KnowledgeSource(
        file_path="frontend/lib/data/services.ts",
        source_name="services",
        section_names=[
            "AI Strategy & Consulting",
            "Custom AI Development",
            "Computer Vision Solutions",
            "AI Training & Education",
            "Smart Systems & IoT",
            "Data Analytics",
        ],
        file_type="ts",
    ),
    KnowledgeSource(
        file_path="frontend/lib/data/sectors.ts",
        source_name="sectors",
        section_names=[
            "Government & Public Sector",
            "Agriculture & Food Security",
            "Healthcare",
            "Education",
            "Enterprise & Manufacturing",
            "Environment & Wildlife",
        ],
        file_type="ts",
    ),
    KnowledgeSource(
        file_path="frontend/lib/data/case-studies.ts",
        source_name="case-studies",
        section_names=["Project details and outcomes"],
        file_type="ts",
    ),
    KnowledgeSource(
        file_path="frontend/lib/data/about.ts",
        source_name="about",
        section_names=[
            "Company information",
            "Founder",
            "Partnerships",
            "Credibility metrics",
        ],
        file_type="ts",
    ),
    KnowledgeSource(
        file_path="frontend/lib/data/trust.ts",
        source_name="trust",
        section_names=["Trust signals", "Testimonials"],
        file_type="ts",
    ),
    KnowledgeSource(
        file_path="frontend/lib/data/technology.ts",
        source_name="technology",
        section_names=["Tech stack and capabilities"],
        file_type="ts",
    ),
]

# JSON data sources within the chatbot module
JSON_DATA_SOURCES: list[KnowledgeSource] = [
    KnowledgeSource(
        file_path="chatbot/data/sources/faq.json",
        source_name="faq",
        section_names=["Frequently asked questions"],
        file_type="json",
    ),
]


def get_all_sources() -> list[KnowledgeSource]:
    """Return all knowledge sources (frontend TS + JSON)."""
    return FRONTEND_DATA_SOURCES + JSON_DATA_SOURCES
