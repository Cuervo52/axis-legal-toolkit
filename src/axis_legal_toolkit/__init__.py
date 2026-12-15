"""Local, heuristic parsing of Mexican legal texts."""
from dataclasses import dataclass
import re

_HEADING = re.compile(
    r"^[ \t]*(?:art[íi]culo|art\.)[ \t]+"
    r"(?P<number>[0-9]+)(?:[º°o])?"
    r"(?P<suffix>[ \t]*-[ \t]*[A-Z](?=[ \t.:–—-]|$)|[ \t]+(?:bis|ter|quáter)\b)?"
    r"[ \t]*[.:–—-]?[ \t]*",
    re.IGNORECASE | re.MULTILINE,
)

@dataclass(frozen=True)
class Article:
    number: str
    text: str

@dataclass(frozen=True)
class Legislation:
    preamble: str
    articles: tuple[Article, ...]

def parse_legislation(text: str) -> Legislation:
    """Split line-leading article headings without truncating article bodies."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    matches = list(_HEADING.finditer(text))
    articles = []
    for i, match in enumerate(matches):
        suffix = match.group("suffix") or ""
        suffix = re.sub(r"\s*-\s*", "-", suffix).strip()
        number = match.group("number")
        if suffix:
            number += suffix.upper() if suffix.startswith("-") else " " + suffix.lower()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        articles.append(Article(number, text[match.end():end].strip()))
    return Legislation(text[:matches[0].start()].strip() if matches else text.strip(), tuple(articles))

def parse_judgment(text: str) -> dict[str, str]:
    """Extract explicitly labelled case number and court, when present."""
    result = {}
    patterns = {
        "expediente": r"\bEXPEDIENTE\s*:\s*([0-9]+/[0-9]+)\b",
        "juzgado": r"\b(Juzgado\s+[^\n,;:]+?\s+de Primera Instancia del Ramo\s+\w+)",
    }
    for key, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            result[key] = match.group(1)
    return result
