import argparse
import re
from collections import Counter
from pathlib import Path

STOP_WORDS = {
    "the", "and", "for", "that", "this", "with", "from", "have", "are", "was",
    "were", "will", "would", "could", "should", "into", "about", "there", "their",
    "what", "when", "where", "which", "while", "also", "been", "being", "both",
    "each", "more", "most", "other", "some", "such", "than", "too", "very", "can",
}


def slugify(text: str) -> str:
    slug = re.sub(r"[^\w\s-]", "", text.lower())
    return re.sub(r"[\s_]+", "-", slug).strip("-")


def extract_tags(text: str, top_n: int = 5) -> list[str]:
    words = re.findall(r"\b[a-zA-Z]{4,}\b", text.lower())
    filtered = [w for w in words if w not in STOP_WORDS]
    counts = Counter(filtered)
    return [word for word, _ in counts.most_common(top_n)]


def organize_markdown(raw_text: str) -> str:
    lines = raw_text.splitlines()
    headings = []
    action_items = []
    cleaned_body = []

    for line in lines:
        stripped = line.strip()

        heading_match = re.match(r"^(#{1,3})\s+(.+)$", stripped)
        if heading_match:
            level = len(heading_match.group(1))
            title = heading_match.group(2).strip()
            headings.append((level, title, slugify(title)))

        if re.search(r"\b(TODO|DEADLINE|ACTION)\s*:", stripped, re.IGNORECASE) or stripped.startswith("- [ ]"):
            clean_task = re.sub(r"^[-*]\s*(\[\s*\])?\s*", "", stripped)
            action_items.append(f"- [ ] {clean_task}")

        cleaned_body.append(line)

    tags = extract_tags(raw_text)
    output_parts = []

    if tags:
        output_parts.append("---")
        output_parts.append(f"tags: [{', '.join(tags)}]")
        output_parts.append("---\n")

    if action_items:
        output_parts.append("## Key Deadlines & Action Items\n")
        output_parts.extend(action_items)
        output_parts.append("")

    if headings:
        output_parts.append("## Table of Contents\n")
        for level, title, anchor in headings:
            indent = "  " * (level - 1)
            output_parts.append(f"{indent}- [{title}](#{anchor})")
        output_parts.append("\n---\n")

    output_parts.extend(cleaned_body)
    return "\n".join(output_parts).strip() + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Organize raw Markdown notes with TOC and extracted tasks.")
    parser.add_argument("input", type=Path, help="Path to raw Markdown or text file")
    parser.add_argument("-o", "--output", type=Path, default=Path("structured_notes.md"), help="Output Markdown path")
    args = parser.parse_args()

    raw_text = args.input.read_text(encoding="utf-8")
    structured = organize_markdown(raw_text)
    args.output.write_text(structured, encoding="utf-8")
    print(f"Organized notes saved to -> {args.output}")


if __name__ == "__main__":
    main()
