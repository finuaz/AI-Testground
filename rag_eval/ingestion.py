from pathlib import Path


def load_documents(directory: str) -> list[dict]:

    documents = []

    for file_path in Path(directory).glob("*"):

        if file_path.suffix not in [".md", ".txt"]:
            continue

        content = file_path.read_text(
            encoding="utf-8"
        )

        if not content.strip():
            continue

        documents.append({
            "source_id": file_path.name,
            "content": content
        })

    return documents


def chunk_text(
    text: str,
    chunk_size: int = 800,
    overlap: int = 120
) -> list[str]:

    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid chunk configuration")

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks