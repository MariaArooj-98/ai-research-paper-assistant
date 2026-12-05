from dataclasses import dataclass


@dataclass(frozen=True)
class Chunk:
    page: int
    start: int
    end: int
    text: str


def chunk_pages(pages, size=900, overlap=120):
    """Return character windows with reproducible page-local offsets."""
    if size <= 0 or not 0 <= overlap < size:
        raise ValueError("Require 0 <= overlap < size")
    chunks = []
    for page, text in enumerate(pages, 1):
        for start in range(0, len(text), size - overlap):
            end = min(len(text), start + size)
            if text[start:end].strip():
                chunks.append(Chunk(page, start, end, text[start:end]))
            if end == len(text):
                break
    return chunks
