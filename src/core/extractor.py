import re
from collections import Counter
from pypdf import PdfReader

STOPWORDS = {
    "the", "and", "is", "are", "was", "were", "in", "on", "of", "to", "a",
    "an", "for", "with", "as", "by", "that", "this", "it", "from", "at",
    "be", "or", "when", "how", "we", "has", "have", "while", "against",
    "uses", "does", "depends", "study", "remember", "moving", "objects",
}


def read_pdf_text(file_obj) -> str:
    """Pulls all text out of an uploaded PDF file."""
    reader = PdfReader(file_obj)
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages)


def normalize_word(word: str) -> str:
    """Turns 'FORCES' or 'velocities' into 'force' or 'velocity'."""
    w = word.lower().strip()
    if w.endswith("ies") and len(w) > 4:
        return w[:-3] + "y"
    if w.endswith("es") and len(w) > 4 and w[:-2] in {"mass", "class", "pass"}:
        return w[:-2]
    if w.endswith("s") and not w.endswith("ss") and len(w) > 3:
        return w[:-1]
    return w


def extract_terms(text: str, known_terms: set[str], max_extra: int = 5) -> dict:
    """Finds known glossary terms and a few extra repeated keywords."""
    if not text or not text.strip():
        return {"matched": [], "extra": []}

    raw_words = re.findall(r"[A-Za-z]+", text)
    normalized = [normalize_word(w) for w in raw_words if len(w) > 2]

    matched_counts = Counter()
    extra_counts = Counter()

    for w in normalized:
        if w in known_terms:
            matched_counts[w] += 1
        elif w not in STOPWORDS and len(w) > 4:
            extra_counts[w] += 1

    matched = [term for term, _ in matched_counts.most_common()]
    extra = [term for term, _ in extra_counts.most_common(max_extra)]
    return {"matched": matched, "extra": extra}
GENERIC_ENGLISH_TERMS = {
    "work", "power", "energy", "force", "speed",
    "distance", "mass", "charge", "current", "wave",
}


def is_science_note(matched_terms: list[str]) -> bool:
    """Returns True only if the text looks like actual Science notes."""
    if not matched_terms:
        return False
    specific_terms = [t for t in matched_terms if t not in GENERIC_ENGLISH_TERMS]
    # Accept if there is at least 1 strong Physics term, or 3+ general Physics terms
    return len(specific_terms) >= 1