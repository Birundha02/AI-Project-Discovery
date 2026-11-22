import pandas as pd

from database.models import get_all_projects

from .config import DEFAULT_TOP_K
from .embeddings import generate_embeddings, generate_embedding
from .faiss_search import create_faiss_index, search_similar_projects
from .hybrid_similarity import (
    calculate_title_similarity,
    calculate_domain_similarity,
    calculate_technology_similarity,
    calculate_hybrid_similarity
)
from .risk_classifier import classify_risk
from .explainability import explain_similarity
from .innovation_gap import analyze_innovation_gap
from .recommendations import generate_recommendations


# Global project data and FAISS index
projects = pd.DataFrame()
faiss_index = None


def refresh_project_index():
    """
    Reload projects from the database and rebuild
    the FAISS similarity index.
    """

    global projects
    global faiss_index

    project_list = get_all_projects()

    if not project_list:
        raise ValueError(
            "No projects found in the database. "
            "Run: python -m database.seed"
        )

    projects = pd.DataFrame(project_list)

    projects["description"] = (
        projects["description"]
        .fillna("")
        .astype(str)
    )

    projects["title"] = (
        projects["title"]
        .fillna("")
        .astype(str)
    )

    projects["domain"] = (
        projects["domain"]
        .fillna("")
        .astype(str)
    )

    projects["technologies"] = (
        projects["technologies"]
        .fillna("")
        .astype(str)
    )

    # Generate embeddings for all project descriptions
    project_descriptions = projects["description"].tolist()

    project_embeddings = generate_embeddings(
        project_descriptions
    )

    # Create new FAISS index
    faiss_index = create_faiss_index(
        project_embeddings
    )

    print(
        f"AI index refreshed successfully. "
        f"Projects indexed: {len(projects)}"
    )


def check_similarity(
    title,
    description,
    domain,
    technologies,
    top_k=DEFAULT_TOP_K,
    exclude_project_id=None
):

    # Make sure the index exists
    if faiss_index is None or projects.empty:
        refresh_project_index()

    submitted_project = {
        "title": str(title),
        "description": str(description),
        "domain": str(domain),
        "technologies": str(technologies)
    }

    # Generate embedding for submitted project
    query_embedding = generate_embedding(description)

    search_k = int(top_k)

    # Search one extra project if we need to exclude
    # the submitted project itself
    if exclude_project_id is not None:
        search_k += 1

    actual_top_k = min(
        search_k,
        len(projects)
    )

    scores, indices = search_similar_projects(
        faiss_index,
        query_embedding,
        actual_top_k
    )

    results = []

    for semantic_score, index in zip(
        scores[0],
        indices[0]
    ):

        index = int(index)

        # Prevent a project from matching itself
        if (
            exclude_project_id is not None
            and int(projects.iloc[index]["id"])
            == int(exclude_project_id)
        ):
            continue

        project = projects.iloc[index]

        existing_project = {
            "id": int(project["id"]),
            "title": str(project["title"]),
            "description": str(project["description"]),
            "domain": str(project["domain"]),
            "technologies": str(project["technologies"])
        }

        # Individual similarity scores
        title_score = calculate_title_similarity(
            title,
            existing_project["title"]
        )

        domain_score = calculate_domain_similarity(
            domain,
            existing_project["domain"]
        )

        technology_score = calculate_technology_similarity(
            technologies,
            existing_project["technologies"]
        )

        # Hybrid similarity
        hybrid_score = calculate_hybrid_similarity(
            float(semantic_score),
            title_score,
            domain_score,
            technology_score
        )

        # Risk classification
        risk = classify_risk(hybrid_score)

        # Explainability
        existing_project.update({
            "semantic_score": float(semantic_score),
            "title_score": float(title_score),
            "domain_score": float(domain_score),
            "technology_score": float(technology_score),
            "hybrid_score": float(hybrid_score),
            "risk": risk
        })

        explanation = explain_similarity(
            submitted_project,
            existing_project
        )

        # Innovation gap
        innovation_gap = analyze_innovation_gap(
            submitted_project,
            existing_project
        )

        # AI recommendations
        recommendations = generate_recommendations(
            submitted_project,
            existing_project,
            innovation_gap
        )

        existing_project["explanation"] = explanation
        existing_project["innovation_gap"] = innovation_gap
        existing_project["recommendations"] = recommendations

        results.append(existing_project)

    # Highest similarity first
    results.sort(
        key=lambda item: item["hybrid_score"],
        reverse=True
    )

    return results[:int(top_k)]


# Build the initial index when the application starts
refresh_project_index()