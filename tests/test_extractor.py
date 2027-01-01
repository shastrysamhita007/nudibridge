
from src.core.extractor import extract_terms, is_science_note, normalize_word
KNOWN = {"force", "velocity", "distance", "scalar", "mass"}


def test_normalize_handles_plurals_and_caps():
    assert normalize_word("FORCES") == "force"
    assert normalize_word("Velocities") == "velocity"
    assert normalize_word("masses") == "mass"


def test_extract_finds_physics_terms():
    note = "A force changes velocity over a distance. Extra words like the and slide stay out."
    result = extract_terms(note, KNOWN)
    assert "force" in result["matched"]
    assert "velocity" in result["matched"]
    assert "distance" in result["matched"]
    assert "the" not in result["extra"]


def test_extract_handles_empty_text():
    assert extract_terms("", KNOWN) == {"matched": [], "extra": []}
    assert extract_terms("   ", KNOWN) == {"matched": [], "extra": []}
def test_rejects_random_non_physics_text():
    assert is_science_note(["work", "current"]) is False
    assert is_science_note(["velocity"]) is True
    assert is_science_note(["work", "energy", "power"]) is False    