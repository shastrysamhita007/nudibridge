from src.core.explainer import explain_paragraph

SAMPLE_GLOSSARY = {
    "velocity": {
        "kannada": "ವೇಗ (Vega)",
        "simple_kn": "ನಿರ್ದಿಷ್ಟ ದಿಕ್ಕಿನಲ್ಲಿ ಸ್ಥಾನಪಲ್ಲಟವಾಗುವ ದರ.",
        "simple_en": "Rate of change of displacement with direction.",
        "analogy": "A train going 60 km/h towards Mysuru.",
    },
    "force": {
        "kannada": "ಬಲ (Bala)",
        "simple_kn": "ತಳ್ಳುವಿಕೆ ಅಥವಾ ಎಳೆಯುವಿಕೆ.",
        "simple_en": "A push or pull on an object.",
        "analogy": "Pushing a bicycle.",
    },
}


def test_explain_paragraph_generates_kannada_and_english():
    text = "A bus moves with velocity. Brakes apply force."
    res = explain_paragraph(text, ["velocity", "force"], SAMPLE_GLOSSARY)
    assert "velocity" in res["summary_en"].lower()
    assert "ವೇಗ" in res["summary_kn"]
    assert len(res["sentences"]) == 2