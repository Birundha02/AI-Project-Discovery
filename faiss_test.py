import pandas as pd
import faiss
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# ==========================================
# 1. Load project dataset
# ==========================================

projects = pd.read_csv("data/projects.csv")

print("Number of projects:", len(projects))


# ==========================================
# 2. Load SBERT model
# ==========================================

model = SentenceTransformer("all-MiniLM-L6-v2")


# ==========================================
# 3. Generate description embeddings
# ==========================================

descriptions = projects["description"].tolist()

description_embeddings = model.encode(
    descriptions,
    convert_to_numpy=True
)

# Normalize embeddings
faiss.normalize_L2(description_embeddings)


# ==========================================
# 4. Create FAISS index
# ==========================================

dimension = description_embeddings.shape[1]

index = faiss.IndexFlatIP(dimension)

index.add(description_embeddings)

print("Projects added to FAISS:", index.ntotal)


# ==========================================
# 5. Get new project details
# ==========================================

print("\n===== ENTER YOUR PROJECT =====")

new_title = input("Project title: ")

new_description = input("Project description: ")

new_domain = input("Project domain: ")

new_technologies = input("Technologies (comma separated): ")


# ==========================================
# 6. Create embedding for new description
# ==========================================

new_description_embedding = model.encode(
    [new_description],
    convert_to_numpy=True
)

faiss.normalize_L2(new_description_embedding)


# ==========================================
# 7. Search using FAISS
# ==========================================

k = 5

scores, indices = index.search(
    new_description_embedding,
    k
)


# ==========================================
# 8. Helper function for technology similarity
# ==========================================

def technology_similarity(new_tech, existing_tech):

    new_set = set(
        tech.strip().lower()
        for tech in new_tech.split(",")
    )

    existing_set = set(
        tech.strip().lower()
        for tech in existing_tech.split(",")
    )

    if len(new_set) == 0 or len(existing_set) == 0:
        return 0.0

    intersection = new_set.intersection(existing_set)
    union = new_set.union(existing_set)

    return len(intersection) / len(union)


# ==========================================
# 9. Calculate hybrid similarity
# ==========================================

results = []

for score, idx in zip(scores[0], indices[0]):

    project = projects.iloc[idx]

    # --------------------------------------
    # Semantic similarity
    # --------------------------------------

    semantic_score = float(score)


    # --------------------------------------
    # Title similarity
    # --------------------------------------

    new_title_embedding = model.encode(
        [new_title],
        convert_to_numpy=True
    )

    existing_title_embedding = model.encode(
        [project["title"]],
        convert_to_numpy=True
    )

    title_score = cosine_similarity(
        new_title_embedding,
        existing_title_embedding
    )[0][0]


    # --------------------------------------
    # Domain similarity
    # --------------------------------------

    if new_domain.strip().lower() == str(
        project["domain"]
    ).strip().lower():

        domain_score = 1.0

    else:

        domain_score = 0.0


    # --------------------------------------
    # Technology similarity
    # --------------------------------------

    technology_score = technology_similarity(
        new_technologies,
        project["technologies"]
    )


    # --------------------------------------
    # Hybrid similarity
    # --------------------------------------

    hybrid_score = (
        0.50 * semantic_score
        + 0.15 * title_score
        + 0.15 * domain_score
        + 0.20 * technology_score
    )


    results.append({
        "title": project["title"],
        "domain": project["domain"],
        "technologies": project["technologies"],
        "semantic": semantic_score,
        "title_score": title_score,
        "domain_score": domain_score,
        "technology_score": technology_score,
        "hybrid": hybrid_score
    })


# ==========================================
# 10. Sort by hybrid similarity
# ==========================================

results.sort(
    key=lambda x: x["hybrid"],
    reverse=True
)
# ==========================================
# 10. Risk classification
# ==========================================

def classify_risk(score):

    if score >= 0.75:
        return "HIGH"

    elif score >= 0.50:
        return "MODERATE"

    else:
        return "LOW"

# ==========================================
# 11. Display results
# ==========================================

print("\n========================================")
print("      HYBRID SIMILARITY RESULTS")
print("========================================")


for rank, result in enumerate(results, start=1):
    risk_level = classify_risk(result["hybrid"])
    print(f"\nRank {rank}")

    print("Title:", result["title"])

    print("Domain:", result["domain"])

    print(
        "Technologies:",
        result["technologies"]
    )

    print(
        "Semantic Similarity:",
        round(result["semantic"] * 100, 2),
        "%"
    )

    print(
        "Title Similarity:",
        round(result["title_score"] * 100, 2),
        "%"
    )

    print(
        "Domain Similarity:",
        round(result["domain_score"] * 100, 2),
        "%"
    )

    print(
        "Technology Similarity:",
        round(result["technology_score"] * 100, 2),
        "%"
    )

    print(
        "HYBRID SCORE:",
        round(result["hybrid"] * 100, 2),
        "%"
    )
    print("SIMILARITY RISK:", risk_level)