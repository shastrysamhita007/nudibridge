import re
from src.core.extractor import normalize_word


def split_sentences(text: str) -> list[str]:
    """Splits a paragraph cleanly into sentences."""
    cleaned = re.sub(r"\s+", " ", text.strip())
    if not cleaned:
        return []
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", cleaned) if s.strip()]


def explain_paragraph(
    raw_text: str, matched_terms: list[str], glossary: dict
) -> dict:
    """Builds an Easy English + Kannada paragraph recap and sentence breakdown."""
    matched_set = set(matched_terms)
    sentences = split_sentences(raw_text)
    sentence_guides = []

    for sentence in sentences:
        words = [normalize_word(w) for w in re.findall(r"[A-Za-z]+", sentence)]
        seen = []
        for w in words:
            if w in matched_set and w in glossary and w not in seen:
                seen.append(w)
        if not seen:
            continue

        easy_en_parts = [
            f"{t.title()} means {glossary[t]['simple_en'][0].lower() + glossary[t]['simple_en'][1:]}"
            for t in seen
        ]
        easy_kn_parts = [
            f"{glossary[t]['kannada']}: {glossary[t]['simple_kn']}"
            for t in seen
        ]
        sentence_guides.append({
            "sentence": sentence,
            "terms": seen,
            "easy_en": " ".join(easy_en_parts),
            "easy_kn": " ".join(easy_kn_parts),
        })

    en_names = ", ".join(t.title() for t in matched_terms if t in glossary)
    kn_names = ", ".join(glossary[t]["kannada"] for t in matched_terms if t in glossary)

    summary_en = (
        f"In simple words, this paragraph explains how {en_names} work together. "
        "Once you picture each term using the everyday examples above, "
        "re-read the sentences below to see how every idea connects."
    )
    summary_kn = (
        f"ಸರಳವಾಗಿ ಹೇಳುವುದಾದರೆ, ಈ ಪ್ಯಾರಾಗ್ರಾಫ್ ಮುಖ್ಯವಾಗಿ {kn_names} "
        "ಪರಿಕಲ್ಪನೆಗಳ ಬಗ್ಗೆ ವಿವರಿಸುತ್ತದೆ. ಮೇಲಿನ ಉದಾಹರಣೆಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಂಡ ನಂತರ, "
        "ಕೆಳಗಿನ ಪ್ರತಿ ವಾಕ್ಯದ ಅರ್ಥವನ್ನು ಓದಿದರೆ ಇಡೀ ಪಾಠ ಸುಲಭವಾಗಿ ಅರ್ಥವಾಗುತ್ತದೆ."
    )

    return {
        "summary_en": summary_en,
        "summary_kn": summary_kn,
        "sentences": sentence_guides,
    }