import re
from typing import Any

SECTION_HEADING_PATTERNS = [
    r"^\s*Abstract",
    r"^\s*Introduction",
    r"^\s*Related Work",
    r"^\s*Background",
    r"^\s*Method",
    r"^\s*Methodology",
    r"^\s*Approach",
    r"^\s*Experiments",
    r"^\s*Results",
    r"^\s*Discussion",
    r"^\s*Conclusion",
    r"^\s*References",
    r"^\s*Acknowledg",
]


def section_chunker(raw_text: str, chunk_size: int = 600) -> list[dict[str, Any]]:
    headings = [re.compile(pattern, re.I | re.M) for pattern in SECTION_HEADING_PATTERNS]
    spans: list[tuple[int, str]] = []
    for pattern in headings:
        for match in pattern.finditer(raw_text):
            spans.append((match.start(), match.group(0).strip()))
    spans.sort()

    if not spans:
        return split_to_chunks(raw_text, chunk_size)

    sections: list[dict[str, Any]] = []
    for i, (start, title) in enumerate(spans):
        end = spans[i + 1][0] if i + 1 < len(spans) else len(raw_text)
        section_text = raw_text[start:end].strip()
        sections.extend(split_to_chunks(section_text, chunk_size, title))
    return sections


def split_to_chunks(text: str, chunk_size: int, heading: str | None = None) -> list[dict[str, Any]]:
    tokens = text.split()
    chunks: list[dict[str, Any]] = []
    for i in range(0, len(tokens), chunk_size):
        chunk = " ".join(tokens[i : i + chunk_size]).strip()
        if chunk:
            chunks.append({"heading": heading or "body", "content": chunk})
    return chunks
