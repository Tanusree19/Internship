
import re


def split_into_sections(text):
    """Split a document using Markdown headings."""
    parts = re.split(r"(?m)(?=^#{1,6}\s+)", text)

    sections = []

    for part in parts:
        part = part.strip()
        if part:
            sections.append(part)

    return sections


def chunk_text(text, chunk_size=800, overlap=100):
    """Create section-aware chunks with overlapping characters."""

    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid chunk_size or overlap")

    sections = split_into_sections(text)
    chunks = []

    for section in sections:
        start = 0

        while start < len(section):
            end = min(start + chunk_size, len(section))
            chunk = section[start:end].strip()

            if chunk:
                chunks.append(chunk)

            if end == len(section):
                break

            start = end - overlap

    return chunks


if __name__ == "__main__":
    sample_text = (
        "# Introduction\n"
        + ("MAF Agent Builder processes documents for semantic search. " * 30)
        + "\n# Data Processing\n"
        + ("Documents are divided into smaller chunks for embedding. " * 30)
    )

    chunks = chunk_text(sample_text)

    print("Total chunks:", len(chunks))

    for index, chunk in enumerate(chunks, start=1):
        print(f"\nChunk {index}")
        print("Characters:", len(chunk))
        print(chunk[:100], "...")