
def split_text(text, chunk_size=500, overlap=100):
    """
    Split document text into smaller chunks.

    chunk_size: Maximum number of characters per chunk.
    overlap: Number of overlapping characters.
    """

    if not text or not text.strip():
        raise ValueError("Document text cannot be empty.")

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "Overlap must be non-negative and smaller than chunk size."
        )

    text = text.strip()

    chunks = []
    start = 0

    while start < len(text):

        end = min(start + chunk_size, len(text))

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end == len(text):
            break

        start = end - overlap

    return chunks
