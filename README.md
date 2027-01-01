# NudiBridge (ನುಡಿBridge)

**An offline Kannada–English concept-gap mapper and study companion for 1st PUC Science students transitioning from 10th std Kannada-medium schools.**

- **Live Demo:** [Open NudiBridge on Streamlit](https://nxk6gplxufg6wdu64wyumb.streamlit.app/) *(Hosted on Streamlit free tier — please allow ~20–30s if waking from sleep.)*
- **Demo Video:** [Watch Working Walkthrough](https://drive.google.com/file/d/1TRcX96WPQOhHifDorjNDu5i1QByhUcmy/view?usp=sharing)

---

## Problem Statement

Every year across Karnataka, thousands of students transition from **10th standard Kannada-medium schools** into **1st PUC English-medium Science**. Most of them already understand the core intuition behind science, yet they struggle because:
1. Dense English technical jargon (*displacement, inertia, semiconductor, photon*) appears without linking back to the Kannada terms they learned in SSLC.
2. Standard translators translate words in isolation—they never tell a student **which foundational concept must be learned first**.
3. Paid AI tools require constant internet, cost money, and can hallucinate textbook definitions.

## Approach & Key Engineering Decisions

**NudiBridge** runs **100% offline** using deterministic Python logic, a curated 30-term 1st PUC Physics & Electronics Kannada–English glossary, and a prerequisite **Directed Acyclic Graph (DAG)**:

1. **Extract & Filter (`src/core/extractor.py`):** Parses pasted text, `.txt`, or `.pdf` lecture notes, normalizes plurals and capitalization (`FORCES` → `force`), and filters out non-science documents that only match generic everyday English words (like *work* or *force*) to prevent false positives.
2. **Order Concepts (`src/core/graph_builder.py`):** Runs a **topological sort** (Kahn's algorithm) over `data/prerequisites.json` with configurable depth—automatically adding missing foundation concepts before advanced ones while guarding against dependency cycles.
3. **Bilingual Concept Cards (`src/core/glossary.py`):** Displays each term's Kannada textbook name, **ಕನ್ನಡ ವಿವರಣೆ (Kannada explanation)**, Simple English meaning, and an everyday analogy, with a safe `"Definition pending"` fallback for unknown terms.
4. **Full Paragraph Recap (`src/core/explainer.py`):** Breaks the student's paragraph sentence-by-sentence into clean **ಕನ್ನಡದಲ್ಲಿ ವಿವರಣೆ** and **Easy English** explanations at the end once individual concepts are clear.
5. **Offline Export (`src/export.py`):** Generates a downloadable Markdown (`.md`) revision sheet students can study without internet.

## Screenshots

| Learning Path & Kannada–English Cards | Full Paragraph Explained (ಕನ್ನಡ + English) | Smart Filtering / Export |
| :---: | :---: | :---: |
| [assets/demo_1.png] | [assets/demo_2.png] | [assets/demo_3.png] |

## Tech Stack

- **Language:** Python 3.11
- **Core Logic:** Pure Python (`collections`, `re`, `json`, `pathlib`) + `pypdf` for PDF text extraction
- **Web UI & Deployment:** Streamlit (deployed on Streamlit Community Cloud)
- **Testing & CI:** `pytest` + GitHub Actions (`.github/workflows/ci.yml`)

## Project Structure

```text
nudibridge/
├── assets/                 # Demo screenshots
├── data/
│   ├── glossary.json       # Curated 1st PUC Kannada–English glossary & analogies
│   └── prerequisites.json  # Concept dependency DAG
├── sample_notes/           # Bundled 1st PUC sample note for 1-click testing
├── src/
│   ├── core/               # Pure business logic (separated from UI for testability)
│   │   ├── extractor.py    # PDF/text cleaning, normalization & science-note filter
│   │   ├── graph_builder.py# Prerequisite collector & topological sorter
│   │   ├── glossary.py     # Safe Kannada–English lookup with fallback
│   │   └── explainer.py    # Sentence-by-sentence Kannada & Easy English recap
│   └── export.py           # Offline Markdown study-sheet formatter
├── tests/                  # Automated pytest unit tests
├── .github/workflows/ci.yml# GitHub Actions CI pipeline
├── app.py                  # Thin Streamlit UI
└── requirements.txt
```

## Run Locally

```bash
# 1. Clone the repository
git clone [https://github.com/shastrysamhita007/nudibridge.git](https://github.com/shastrysamhita007/nudibridge.git)
cd nudibridge

# 2. Create and activate a virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
# source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch the app
streamlit run app.py
```

## Automated Tests & CI (Bonus)

Core logic lives in `src/core/` completely separate from the Streamlit UI so every critical component is unit-tested automatically on every push via **GitHub Actions** (`.github/workflows/ci.yml`).

Run the test suite locally:
```bash
python -m pytest -v
```

### What the tests check & why they matter
- **`tests/test_extractor.py`**: Verifies plural/case normalization (`FORCES` → `force`), accurate term extraction, graceful handling of empty input, and rejection of non-science documents that only match generic everyday words (`work`, `force`, `current`)—preventing false positives on unrelated PDFs.
- **`tests/test_graph_builder.py`**: Verifies foundational concepts always appear before advanced ones (`scalar → distance → speed`) and ensures cycles in `prerequisites.json` raise a clear `ValueError` instead of infinite-looping.
- **`tests/test_glossary.py`**: Verifies case/plural lookup and safe `"Definition pending"` fallbacks for unknown terms so the app never crashes on new chapters.
- **`tests/test_explainer.py`**: Verifies that the sentence-by-sentence explainer generates both Kannada (`ಕನ್ನಡ`) and Easy English recaps accurately.