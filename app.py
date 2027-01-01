from pathlib import Path
import streamlit as st

from src.core.explainer import explain_paragraph
from src.core.extractor import extract_terms, is_science_note, read_pdf_text
from src.core.glossary import load_json, lookup_term
from src.core.graph_builder import order_concepts
from src.export import build_markdown_sheet

ROOT = Path(__file__).resolve().parent
GLOSSARY_PATH = ROOT / "data" / "glossary.json"
PREREQS_PATH = ROOT / "data" / "prerequisites.json"
SAMPLE_PATH = ROOT / "sample_notes" / "sample_1st_puc_motion.txt"

st.set_page_config(page_title="NudiBridge — 1st PUC Kannada–English", layout="centered")

glossary = load_json(GLOSSARY_PATH)
prereqs = load_json(PREREQS_PATH)
known_terms = set(glossary.keys())

st.title("NudiBridge (ನುಡಿBridge)")
st.caption(
    "Turn English 1st PUC Science notes into an ordered Kannada–English learning path "
    "with everyday analogies—built for students transitioning from 10th std Kannada medium."
)

input_mode = st.radio(
    "Choose your lecture notes:",
    ["Try Sample 1st PUC Note", "Paste Text", "Upload PDF / TXT"],
    horizontal=True,
)

raw_text = ""
if input_mode == "Try Sample 1st PUC Note":
    raw_text = SAMPLE_PATH.read_text(encoding="utf-8")
    with st.expander("Preview sample note", expanded=False):
        st.write(raw_text)
elif input_mode == "Paste Text":
    raw_text = st.text_area(
        "Paste English lecture notes here:",
        height=160,
        placeholder="Example: A moving bus has velocity and acceleration. Friction acts against force...",
    )
else:
    uploaded = st.file_uploader("Upload a .pdf or .txt file", type=["pdf", "txt"])
    if uploaded is not None:
        if uploaded.name.lower().endswith(".pdf"):
            raw_text = read_pdf_text(uploaded)
        else:
            raw_text = uploaded.read().decode("utf-8", errors="ignore")

deep_chain = st.checkbox(
    "Include full deep foundation chain (all earlier chapters)",
    value=False,
)
show_para_explain = st.checkbox(
    "Explain the full paragraph in Easy English & ಕನ್ನಡ at the end",
    value=True,
)

if st.button("Build My Learning Path", type="primary"):
    result = extract_terms(raw_text, known_terms)
    matched = result["matched"]
    extra = result["extra"]

    if not is_science_note(matched):
        st.warning(
            "This doesn't look like 1st PUC Physics notes (only everyday words like "
            "'work' or 'force' were spotted). Please upload Physics notes or try the sample note!"
        )
        st.stop()

    try:
        ordered_terms = order_concepts(
            matched, prereqs, max_depth=None if deep_chain else 1
        )
    except ValueError as err:
        st.error(str(err))
        st.stop()

    matched_set = set(matched)
    entries = [lookup_term(term, glossary) for term in ordered_terms]
    added_foundations = len(ordered_terms) - len(matched)

    col1, col2, col3 = st.columns(3)
    col1.metric("Terms Found", len(matched))
    col2.metric("Foundations Added", max(added_foundations, 0))
    col3.metric("Total Steps", len(ordered_terms))

    st.subheader("Your Learning Order (Basics → Advanced)")
    st.info(" → ".join(term.title() for term in ordered_terms))

    st.subheader("Kannada–English Concept Cards")
    for idx, item in enumerate(entries, start=1):
        reqs = prereqs.get(item["term"], [])
        req_text = ", ".join(r.title() for r in reqs) if reqs else "None — start here!"
        tag = "Found in notes" if item["term"] in matched_set else "Foundation to learn first"
        with st.expander(
            f"{idx}. {item['term'].title()} — {item['kannada']}  ({tag})",
            expanded=(idx <= 3),
        ):
            st.markdown(f"**ಕನ್ನಡ ವಿವರಣೆ (Kannada):** {item['simple_kn']}")
            st.markdown(f"**Simple English meaning:** {item['simple_en']}")
            st.markdown(f"**Everyday analogy:** {item['analogy']}")
            st.markdown(f"**Learn before this:** {req_text}")

    if show_para_explain:
        st.subheader("Full Paragraph Explained (Easy English + ಕನ್ನಡ)")
        explanation = explain_paragraph(raw_text, matched, glossary)
        tab_kn, tab_en = st.tabs(["ಕನ್ನಡದಲ್ಲಿ ವಿವರಣೆ (Kannada)", "Easy English"])

        with tab_kn:
            st.success(explanation["summary_kn"])
            for idx, item in enumerate(explanation["sentences"], start=1):
                st.markdown(f"**ವಾಕ್ಯ {idx}:** *\"{item['sentence']}\"*")
                st.markdown(f"👉 {item['easy_kn']}")
                st.write("")

        with tab_en:
            st.info(explanation["summary_en"])
            for idx, item in enumerate(explanation["sentences"], start=1):
                st.markdown(f"**Sentence {idx}:** *\"{item['sentence']}\"*")
                st.markdown(f"👉 {item['easy_en']}")
                st.write("")

    if extra:
        st.subheader("Other Repeated Keywords Spotted")
        st.caption("These words appeared in your notes but aren't in the starter glossary yet:")
        st.write(", ".join(f"`{word}`" for word in extra))

    markdown_sheet = build_markdown_sheet(entries, prereqs)
    st.download_button(
        label="Download Offline Study Sheet (.md)",
        data=markdown_sheet,
        file_name="nudibridge_study_sheet.md",
        mime="text/markdown",
    )