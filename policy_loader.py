import re
from pathlib import Path

POLICY_DIR = Path(__file__).resolve().parent / "policies"
SECTION_HEADING = re.compile(r"^##[ \t]+(\d+)\.[ \t]+.+$", re.MULTILINE)


def load_policy_sections():
    sections = []

    for policy_file in sorted(POLICY_DIR.glob("*.md")):
        text = policy_file.read_text(encoding="utf-8-sig")
        headings = list(SECTION_HEADING.finditer(text))

        for index, heading in enumerate(headings):
            next_heading = headings[index + 1] if index + 1 < len(headings) else None
            end = next_heading.start() if next_heading else len(text)

            sections.append({
                "doc_id": policy_file.stem,
                "section": heading.group(1),
                "text": text[heading.end():end].strip(),
            })

    return sections


if __name__ == "__main__":
    sections = load_policy_sections()
    print(f"Loaded {len(sections)} sections from {len({s['doc_id'] for s in sections})} policies.")

    for section in sections:
        if section["doc_id"] == "01_annual_leave_policy" and section["section"] == "3":
            print(section["text"])