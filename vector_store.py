import faiss
import numpy as np


def create_vector_store(embeddings):
    """
    Create a FAISS vector index from embeddings.
    """

    if embeddings is None or len(embeddings) == 0:
        raise ValueError("No embeddings provided.")

    embeddings = np.asarray(embeddings, dtype="float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)

    return index


def search_similar_chunks(index, query_embedding, top_k=3):
    """
    Search for the most similar document chunks.
    """

    query_embedding = np.asarray(
        query_embedding,
        dtype="float32"
    ).reshape(1, -1)

    scores, indices = index.search(query_embedding, top_k)

    return scores[0], indices[0]