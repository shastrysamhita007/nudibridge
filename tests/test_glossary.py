from src.core.glossary import lookup_term

SAMPLE_GLOSSARY = {
    "force": {
        "kannada": "ಬಲ (Bala)",
        "simple_en": "A push or pull.",
        "analogy": "Pushing a stalled bicycle.",
    }
}


def test_lookup_matches_case_and_plural():
    item = lookup_term("FORCES", SAMPLE_GLOSSARY)
    assert item["found"] is True
    assert item["term"] == "force"
    assert "ಬಲ" in item["kannada"]


def test_lookup_fallback_for_unknown_term():
    item = lookup_term("quantum", SAMPLE_GLOSSARY)
    assert item["found"] is False
    assert "pending" in item["kannada"].lower()