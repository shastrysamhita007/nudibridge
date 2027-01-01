def build_markdown_sheet(ordered_entries: list[dict], prereq_map: dict) -> str:
    """Creates a neat Markdown revision sheet from ordered glossary entries."""
    lines = ["# NudiBridge — 1st PUC Study Sheet", ""]
    for idx, item in enumerate(ordered_entries, start=1):
        reqs = prereq_map.get(item["term"], [])
        req_text = ", ".join(r.title() for r in reqs) if reqs else "None (start here!)"
        lines.extend([
            f"## {idx}. {item['term'].title()} — {item['kannada']}",
            f"- **ಕನ್ನಡ ವಿವರಣೆ (Kannada):** {item['simple_kn']}",
            f"- **Simple English:** {item['simple_en']}",
            f"- **Everyday example:** {item['analogy']}",
            f"- **Learn before this:** {req_text}",
            "",
        ])
    return "\n".join(lines)