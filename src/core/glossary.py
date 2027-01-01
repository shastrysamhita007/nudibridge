import json
from pathlib import Path
from src.core.extractor import normalize_word


def load_json(path: str | Path) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def lookup_term(term: str, glossary: dict) -> dict:
    """Returns Kannada meaning and analogy, or a friendly fallback."""
    key = normalize_word(term)
    if key in glossary:
        entry = glossary[key]
        return {
            "term": key,
            "kannada": entry["kannada"],
            "simple_en": entry["simple_en"],
            "analogy": entry["analogy"],
            "found": True,
        }
    return {
        "term": key,
        "kannada": "ಇನ್ನಷ್ಟು ಸೇರಿಸಬೇಕಿದೆ (Definition pending)",
        "simple_en": "Not in the starter 1st PUC glossary yet.",
        "analogy": "Ask your teacher or add this term to data/glossary.json.",
        "found": False,
    }