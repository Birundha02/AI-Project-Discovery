from sklearn.metrics.pairwise import cosine_similarity

from .embeddings import generate_embedding

from .config import (
    SEMANTIC_WEIGHT,
    TITLE_WEIGHT,
    DOMAIN_WEIGHT,
    TECHNOLOGY_WEIGHT
)


# ==========================================
# TITLE SIMILARITY
# ==========================================

def calculate_title_similarity(title1, title2):
    """
    Calculate semantic similarity between
    two project titles using SBERT.
    """

    embedding1 = generate_embedding(
        str(title1)
    )

    embedding2 = generate_embedding(
        str(title2)
    )

    similarity = cosine_similarity(
        embedding1,
        embedding2
    )[0][0]

    return float(similarity)


# ==========================================
# DOMAIN SIMILARITY
# ==========================================

def calculate_domain_similarity(domain1, domain2):
    """
    Calculate domain similarity.

    Current prototype:
    exact domain match = 1
    different domain = 0
    """

    domain1 = str(domain1).strip().lower()
    domain2 = str(domain2).strip().lower()

    if domain1 == domain2:
        return 1.0

    return 0.0


# ==========================================
# TECHNOLOGY SIMILARITY
# ==========================================

def calculate_technology_similarity(
    technologies1,
    technologies2
):
    """
    Calculate technology overlap using:

        intersection / union

    This is a Jaccard-style similarity.
    """

    set1 = {
        item.strip().lower()
        for item in str(technologies1).split(",")
        if item.strip()
    }

    set2 = {
        item.strip().lower()
        for item in str(technologies2).split(",")
        if item.strip()
    }

    if not set1 or not set2:
        return 0.0

    intersection = set1.intersection(set2)
    union = set1.union(set2)

    if not union:
        return 0.0

    return len(intersection) / len(union)


# ==========================================
# HYBRID SIMILARITY
# ==========================================

def calculate_hybrid_similarity(
    semantic_score,
    title_score,
    domain_score,
    technology_score
):
    """
    Calculate the weighted hybrid similarity.

    S_hybrid =
        w1 * semantic
        + w2 * title
        + w3 * domain
        + w4 * technology
    """

    hybrid_score = (

        SEMANTIC_WEIGHT * semantic_score

        + TITLE_WEIGHT * title_score

        + DOMAIN_WEIGHT * domain_score

        + TECHNOLOGY_WEIGHT * technology_score

    )

    return float(hybrid_score)