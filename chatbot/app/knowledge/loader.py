"""Knowledge base loader — parses TypeScript data files and JSON.

Extracts text content (titles, descriptions, deliverables, methodology text)
from frontend TypeScript data files and JSON files, converting them into
plain-text documents with metadata tags (source file, section name).

Handles both .ts and .json files. Processes files sequentially for
memory efficiency — one file at a time.
"""

import json
import re
from pathlib import Path

from app.rag.chunker import Document

from .sources import KnowledgeSource, get_project_root


def load_source(source: KnowledgeSource) -> list[Document]:
    """Load a single knowledge source file and extract documents.

    Args:
        source: The KnowledgeSource describing the file to load.

    Returns:
        A list of Document objects extracted from the source file.
        Returns an empty list if the file cannot be found or parsed.
    """
    project_root = get_project_root()
    file_path = project_root / source.file_path

    if not file_path.exists():
        return []

    content = file_path.read_text(encoding="utf-8")

    if source.file_type == "json":
        return _parse_json_file(content, source)
    elif source.file_type == "ts":
        return _parse_typescript_file(content, source)

    return []


def load_all_sources(sources: list[KnowledgeSource]) -> list[Document]:
    """Load all knowledge sources sequentially.

    Processes one source file at a time to avoid holding multiple
    large documents in memory simultaneously.

    Args:
        sources: List of KnowledgeSource definitions to load.

    Returns:
        A flat list of all documents extracted from all sources.
    """
    all_documents: list[Document] = []

    for source in sources:
        docs = load_source(source)
        all_documents.extend(docs)

    return all_documents


def _parse_json_file(content: str, source: KnowledgeSource) -> list[Document]:
    """Parse a JSON file and extract documents.

    Supports two JSON structures:
    - Array of objects with 'question' and 'answer' fields (FAQ format)
    - Array of objects with arbitrary string fields

    Args:
        content: The raw JSON file content.
        source: The KnowledgeSource metadata.

    Returns:
        A list of Document objects.
    """
    try:
        data = json.loads(content)
    except json.JSONDecodeError:
        return []

    documents: list[Document] = []

    if isinstance(data, list):
        for i, item in enumerate(data):
            if isinstance(item, dict):
                doc_text = _extract_json_object_text(item)
                if doc_text.strip():
                    section = item.get("question", item.get("title", f"Item {i + 1}"))
                    documents.append(
                        Document(
                            text=doc_text,
                            metadata={
                                "source": source.source_name,
                                "section": section,
                                "file": source.file_path,
                            },
                        )
                    )
    elif isinstance(data, dict):
        doc_text = _extract_json_object_text(data)
        if doc_text.strip():
            documents.append(
                Document(
                    text=doc_text,
                    metadata={
                        "source": source.source_name,
                        "section": source.section_names[0] if source.section_names else "content",
                        "file": source.file_path,
                    },
                )
            )

    return documents


def _extract_json_object_text(obj: dict) -> str:
    """Extract readable text from a JSON object.

    Concatenates all string values and list-of-string values
    into a single plain-text representation.
    """
    parts: list[str] = []

    for key, value in obj.items():
        if isinstance(value, str) and value.strip():
            parts.append(f"{key}: {value}")
        elif isinstance(value, list):
            string_items = [item for item in value if isinstance(item, str)]
            if string_items:
                items_text = "; ".join(string_items)
                parts.append(f"{key}: {items_text}")

    return "\n".join(parts)


def _parse_typescript_file(content: str, source: KnowledgeSource) -> list[Document]:
    """Parse a TypeScript data file and extract text content.

    Uses regex-based extraction to pull string content from TypeScript
    object literals. Extracts titles, descriptions, deliverables,
    methodology text, and other string fields.

    This approach avoids needing a full TS parser — it identifies object
    blocks in arrays and extracts string field values.

    Args:
        content: The raw TypeScript file content.
        source: The KnowledgeSource metadata.

    Returns:
        A list of Document objects.
    """
    # Route to specific parsers based on source name
    parser_map = {
        "services": _parse_services_ts,
        "sectors": _parse_sectors_ts,
        "case-studies": _parse_case_studies_ts,
        "about": _parse_about_ts,
        "trust": _parse_trust_ts,
        "technology": _parse_technology_ts,
    }

    parser = parser_map.get(source.source_name)
    if parser:
        return parser(content, source)

    # Fallback: generic string extraction
    return _generic_ts_extraction(content, source)


def _parse_services_ts(content: str, source: KnowledgeSource) -> list[Document]:
    """Parse services.ts — extract service details as documents."""
    documents: list[Document] = []

    # Find all object blocks in the services array
    objects = _extract_ts_array_objects(content)

    for obj in objects:
        title = _extract_field(obj, "title")
        description = _extract_field(obj, "description")
        methodology = _extract_field(obj, "methodology")
        deliverables = _extract_array_field(obj, "deliverables")
        differentiators = _extract_array_field(obj, "differentiators")

        if not title:
            continue

        parts = [f"Service: {title}"]
        if description:
            parts.append(f"Description: {description}")
        if methodology:
            parts.append(f"Methodology: {methodology}")
        if deliverables:
            parts.append(f"Deliverables: {'; '.join(deliverables)}")
        if differentiators:
            parts.append(f"Differentiators: {'; '.join(differentiators)}")

        documents.append(
            Document(
                text="\n".join(parts),
                metadata={
                    "source": source.source_name,
                    "section": title,
                    "file": source.file_path,
                },
            )
        )

    return documents


def _parse_sectors_ts(content: str, source: KnowledgeSource) -> list[Document]:
    """Parse sectors.ts — extract sector information as documents."""
    documents: list[Document] = []

    objects = _extract_ts_array_objects(content)

    for obj in objects:
        name = _extract_field(obj, "name")
        description = _extract_field(obj, "description")
        status = _extract_field(obj, "status")

        if not name:
            continue

        parts = [f"Sector: {name}"]
        if description:
            parts.append(f"Description: {description}")
        if status:
            parts.append(f"Status: {status}")

        # Extract project references
        projects = _extract_project_references(obj)
        if projects:
            parts.append(f"Projects: {'; '.join(projects)}")

        documents.append(
            Document(
                text="\n".join(parts),
                metadata={
                    "source": source.source_name,
                    "section": name,
                    "file": source.file_path,
                },
            )
        )

    return documents


def _parse_case_studies_ts(content: str, source: KnowledgeSource) -> list[Document]:
    """Parse case-studies.ts — extract case study details as documents."""
    documents: list[Document] = []

    objects = _extract_ts_array_objects(content)

    for obj in objects:
        client = _extract_field(obj, "client")
        sector = _extract_field(obj, "sector")
        problem = _extract_field(obj, "problem")
        solution = _extract_field(obj, "solution")
        outcome = _extract_field(obj, "outcome")
        year = _extract_field(obj, "year")

        if not client:
            continue

        parts = [f"Case Study: {client}"]
        if sector:
            parts.append(f"Sector: {sector}")
        if year:
            parts.append(f"Year: {year}")
        if problem:
            parts.append(f"Problem: {problem}")
        if solution:
            parts.append(f"Solution: {solution}")
        if outcome:
            parts.append(f"Outcome: {outcome}")

        section_title = f"{client} ({year})" if year else client
        documents.append(
            Document(
                text="\n".join(parts),
                metadata={
                    "source": source.source_name,
                    "section": section_title,
                    "file": source.file_path,
                },
            )
        )

    return documents


def _parse_about_ts(content: str, source: KnowledgeSource) -> list[Document]:
    """Parse about.ts — extract company info, founder, partnerships, metrics."""
    documents: list[Document] = []

    # Extract company overview string
    overview_match = re.search(
        r'export\s+const\s+companyOverview\s*:\s*string\s*=\s*"([^"]*(?:\\.[^"]*)*)"',
        content,
    )
    if not overview_match:
        # Try template literal
        overview_match = re.search(
            r"export\s+const\s+companyOverview\s*:\s*string\s*=\s*`([^`]*)`",
            content,
        )

    # Extract companyInfo object
    company_info_match = re.search(
        r"export\s+const\s+companyInfo\s*:\s*CompanyInfo\s*=\s*\{([^}]+(?:\{[^}]*\}[^}]*)*)\}",
        content,
    )

    company_parts = ["Company: Guru Technology"]
    if overview_match:
        overview = overview_match.group(1).replace("\\n", "\n").replace('\\"', '"')
        company_parts.append(f"Overview: {overview}")

    if company_info_match:
        info_block = company_info_match.group(1)
        address = _extract_field(info_block, "address")
        email = _extract_field(info_block, "email")
        website = _extract_field(info_block, "website")
        founding_date = _extract_field(info_block, "foundingDate")

        if address:
            company_parts.append(f"Address: {address}")
        if email:
            company_parts.append(f"Email: {email}")
        if website:
            company_parts.append(f"Website: {website}")
        if founding_date:
            company_parts.append(f"Founded: {founding_date}")

    documents.append(
        Document(
            text="\n".join(company_parts),
            metadata={
                "source": source.source_name,
                "section": "Company information",
                "file": source.file_path,
            },
        )
    )

    # Extract founder info
    founder_match = re.search(
        r"export\s+const\s+founder\s*:\s*FounderInfo\s*=\s*\{([^}]+(?:\[[^\]]*\][^}]*)*)\}",
        content,
    )
    if founder_match:
        founder_block = founder_match.group(1)
        name = _extract_field(founder_block, "name")
        title = _extract_field(founder_block, "title")
        qualification = _extract_field(founder_block, "qualification")
        domains = _extract_array_field(founder_block, "researchDomains")

        if name:
            founder_parts = [f"Founder: {name}"]
            if title:
                founder_parts.append(f"Title: {title}")
            if qualification:
                founder_parts.append(f"Qualification: {qualification}")
            if domains:
                founder_parts.append(f"Research Domains: {'; '.join(domains)}")

            documents.append(
                Document(
                    text="\n".join(founder_parts),
                    metadata={
                        "source": source.source_name,
                        "section": "Founder",
                        "file": source.file_path,
                    },
                )
            )

    # Extract partnerships
    partners = _extract_array_field(content, "partnerships")
    # Try to extract partner names from the array objects
    partner_names = re.findall(r'name:\s*"([^"]*)"', content.split("partnerships")[1] if "partnerships" in content else "")
    if partner_names:
        documents.append(
            Document(
                text=f"Partners: {'; '.join(partner_names)}",
                metadata={
                    "source": source.source_name,
                    "section": "Partnerships",
                    "file": source.file_path,
                },
            )
        )

    # Extract credibility metrics
    metrics_section = content.split("credibilityMetrics")
    if len(metrics_section) > 1:
        metric_values = re.findall(r'value:\s*(\d+)', metrics_section[1])
        metric_labels = re.findall(r'label:\s*"([^"]*)"', metrics_section[1])
        if metric_values and metric_labels:
            metrics_parts = ["Credibility Metrics:"]
            for val, label in zip(metric_values, metric_labels):
                metrics_parts.append(f"- {val} {label}")
            documents.append(
                Document(
                    text="\n".join(metrics_parts),
                    metadata={
                        "source": source.source_name,
                        "section": "Credibility metrics",
                        "file": source.file_path,
                    },
                )
            )

    return documents


def _parse_trust_ts(content: str, source: KnowledgeSource) -> list[Document]:
    """Parse trust.ts — extract testimonials and trust indicators."""
    documents: list[Document] = []

    # Extract testimonials
    testimonials_section = content.split("testimonials")
    if len(testimonials_section) > 1:
        quotes = re.findall(r'quote:\s*"([^"]*(?:\\.[^"]*)*)"', testimonials_section[1])
        attributions = re.findall(r'attribution:\s*"([^"]*)"', testimonials_section[1])
        organizations = re.findall(r'organization:\s*"([^"]*)"', testimonials_section[1])

        for i, quote in enumerate(quotes):
            attribution = attributions[i] if i < len(attributions) else "Unknown"
            organization = organizations[i] if i < len(organizations) else "Unknown"
            quote_clean = quote.replace("\\n", " ").replace('\\"', '"')

            documents.append(
                Document(
                    text=f"Testimonial from {attribution}, {organization}: \"{quote_clean}\"",
                    metadata={
                        "source": source.source_name,
                        "section": f"Testimonial - {organization}",
                        "file": source.file_path,
                    },
                )
            )

    # Extract trust indicators
    indicators_section = content.split("trustIndicators")
    if len(indicators_section) > 1:
        labels = re.findall(r'label:\s*"([^"]*)"', indicators_section[1])
        descriptions = re.findall(r'description:\s*"([^"]*(?:\\.[^"]*)*)"', indicators_section[1])

        if labels and descriptions:
            parts = ["Trust Indicators:"]
            for label, desc in zip(labels, descriptions):
                desc_clean = desc.replace("\\n", " ").replace('\\"', '"')
                parts.append(f"- {label}: {desc_clean}")

            documents.append(
                Document(
                    text="\n".join(parts),
                    metadata={
                        "source": source.source_name,
                        "section": "Trust signals",
                        "file": source.file_path,
                    },
                )
            )

    return documents


def _parse_technology_ts(content: str, source: KnowledgeSource) -> list[Document]:
    """Parse technology.ts — extract tech categories and pipeline stages."""
    documents: list[Document] = []

    # Extract tech categories
    objects = _extract_ts_array_objects(content)

    # Separate tech categories from pipeline stages by checking for 'methodologies' field
    for obj in objects:
        name = _extract_field(obj, "name")
        methodologies = _extract_array_field(obj, "methodologies")

        if name and methodologies:
            parts = [f"Technology: {name}"]
            parts.append(f"Capabilities: {'; '.join(methodologies)}")
            documents.append(
                Document(
                    text="\n".join(parts),
                    metadata={
                        "source": source.source_name,
                        "section": name,
                        "file": source.file_path,
                    },
                )
            )
            continue

        # Check if it's a pipeline stage
        label = _extract_field(obj, "label")
        description = _extract_field(obj, "description")
        if label and description:
            parts = [f"Pipeline Stage: {label}"]
            parts.append(f"Description: {description}")
            documents.append(
                Document(
                    text="\n".join(parts),
                    metadata={
                        "source": source.source_name,
                        "section": f"Pipeline - {label}",
                        "file": source.file_path,
                    },
                )
            )

    return documents


def _generic_ts_extraction(content: str, source: KnowledgeSource) -> list[Document]:
    """Fallback: extract all quoted strings from a TypeScript file."""
    # Extract all meaningful string values (longer than 20 chars)
    strings = re.findall(r'"([^"]{20,})"', content)

    if not strings:
        return []

    text = "\n".join(strings)
    return [
        Document(
            text=text,
            metadata={
                "source": source.source_name,
                "section": "content",
                "file": source.file_path,
            },
        )
    ]


# --- Helper functions for TypeScript parsing ---


def _extract_ts_array_objects(content: str) -> list[str]:
    """Extract individual object blocks from a TypeScript array literal.

    Finds top-level objects within array brackets [...] by tracking
    brace nesting depth.

    Returns:
        List of string blocks, each representing one object's content.
    """
    objects: list[str] = []

    # Find the start of the main exported array
    # Look for patterns like: export const xxx: Type[] = [
    array_start = re.search(r"export\s+const\s+\w+.*?=\s*\[", content)
    if not array_start:
        # Try without 'export' for nested arrays
        array_start = re.search(r"const\s+\w+.*?=\s*\[", content)

    if not array_start:
        return objects

    pos = array_start.end()
    depth = 0
    obj_start = -1

    while pos < len(content):
        char = content[pos]

        if char == "{":
            if depth == 0:
                obj_start = pos
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0 and obj_start >= 0:
                objects.append(content[obj_start : pos + 1])
                obj_start = -1
        elif char == "]" and depth == 0:
            break

        pos += 1

    return objects


def _extract_field(block: str, field_name: str) -> str | None:
    """Extract a single string field value from a TS object block.

    Handles both regular strings and multi-line strings using quotes.
    """
    # Match: fieldName: "value" or fieldName: 'value'
    pattern = rf'{field_name}\s*:\s*"([^"]*(?:\\.[^"]*)*)"'
    match = re.search(pattern, block)
    if match:
        value = match.group(1).replace("\\n", " ").replace('\\"', '"')
        return value.strip()

    # Try single quotes
    pattern = rf"{field_name}\s*:\s*'([^']*(?:\\.[^']*)*)'"
    match = re.search(pattern, block)
    if match:
        value = match.group(1).replace("\\n", " ").replace("\\'", "'")
        return value.strip()

    # Try numeric/unquoted value
    pattern = rf"{field_name}\s*:\s*(\d+)"
    match = re.search(pattern, block)
    if match:
        return match.group(1)

    return None


def _extract_array_field(block: str, field_name: str) -> list[str]:
    """Extract an array of strings from a TS object block.

    Matches patterns like: fieldName: ["item1", "item2", ...]
    """
    # Find the array start
    pattern = rf"{field_name}\s*:\s*\["
    match = re.search(pattern, block)
    if not match:
        return []

    # Find the closing bracket
    start = match.end()
    depth = 1
    pos = start

    while pos < len(block) and depth > 0:
        if block[pos] == "[":
            depth += 1
        elif block[pos] == "]":
            depth -= 1
        pos += 1

    array_content = block[start : pos - 1]

    # Extract quoted strings from the array content
    items = re.findall(r'"([^"]*(?:\\.[^"]*)*)"', array_content)
    return [item.replace("\\n", " ").replace('\\"', '"').strip() for item in items]


def _extract_project_references(block: str) -> list[str]:
    """Extract project references (name + year) from a sector object block."""
    projects: list[str] = []
    names = re.findall(r'name:\s*"([^"]*)"', block)
    years = re.findall(r'year:\s*"([^"]*)"', block)

    for i, name in enumerate(names):
        year = years[i] if i < len(years) else ""
        projects.append(f"{name} ({year})" if year else name)

    return projects
