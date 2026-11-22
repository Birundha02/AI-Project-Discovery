import faiss


# ==========================================
# CREATE FAISS INDEX
# ==========================================

def create_faiss_index(embeddings):
    """
    Create a FAISS index using inner product.

    When embeddings are normalized,
    inner product is equivalent to
    cosine similarity.
    """

    embeddings = embeddings.copy()

    faiss.normalize_L2(embeddings)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)

    return index


# ==========================================
# SEARCH FAISS INDEX
# ==========================================

def search_similar_projects(
    index,
    query_embedding,
    top_k=5
):
    """
    Search the FAISS index and return
    similarity scores and project indices.
    """

    query_embedding = query_embedding.copy()

    faiss.normalize_L2(query_embedding)

    scores, indices = index.search(
        query_embedding,
        top_k
    )

    return scores, indices