
from sentence_transformers import SentenceTransformer


# Load the embedding model
model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def generate_embeddings(chunks):
    """
    Convert text chunks into numerical vectors.
    """

    if not chunks:
        raise ValueError("No text chunks provided.")

    embeddings = model.encode(
        chunks,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embeddings
