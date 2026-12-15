"""Extract explicit statutory references with source offsets."""
from dataclasses import dataclass
import re

_REFERENCE = re.compile(
    r"\bart[íi]culos?\s+(?P<number>[0-9]+)(?:[º°o])?"
    r"(?P<suffix>\s*-\s*[A-Z]\b|\s+(?:bis|ter|quáter)\b)?",
    re.IGNORECASE,
)

@dataclass(frozen=True)
class Citation:
    number: str
    start: int
    end: int
    text: str

def extract_citations(text: str) -> tuple[Citation, ...]:
    """Find explicit article references; do not infer the governing statute."""
    citations = []
    for match in _REFERENCE.finditer(text):
        suffix = (match.group("suffix") or "").strip()
        suffix = re.sub(r"\s*-\s*", "-", suffix)
        number = match.group("number")
        if suffix:
            number += suffix.upper() if suffix.startswith("-") else " " + suffix.lower()
        citations.append(Citation(number, match.start(), match.end(), match.group()))
    return tuple(citations)
