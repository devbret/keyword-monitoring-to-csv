import re

from .config import KEYWORDS

KEYWORD_PATTERNS = {
    kw: re.compile(rf"\b{re.escape(kw)}\b", re.IGNORECASE) for kw in KEYWORDS
}


def search_keywords(content):
    return [kw for kw, pattern in KEYWORD_PATTERNS.items() if pattern.search(content)]
