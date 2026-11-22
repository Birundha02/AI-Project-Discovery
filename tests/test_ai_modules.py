from ai.embeddings import generate_embedding
from ai.faiss_search import create_faiss_index, search_similar_projects
from ai.hybrid_similarity import (
    calculate_title_similarity,
    calculate_domain_similarity,
    calculate_technology_similarity,
    calculate_hybrid_similarity
)
from ai.risk_classifier import classify_risk
from ai.explainability import explain_similarity
from ai.innovation_gap import analyze_innovation_gap
from ai.recommendations import generate_recommendations
from ai.similarity_engine import check_similarity


def test_embedding_generation():

    embedding = generate_embedding(
        "AI attendance system"
    )

    assert embedding.shape[0] == 1
    assert embedding.shape[1] == 384

    print("✓ Embedding generation")


def test_faiss_search():

    import numpy as np

    embeddings = np.array([
        [1.0, 0.0],
        [0.0, 1.0],
        [1.0, 1.0]
    ], dtype="float32")

    index = create_faiss_index(
        embeddings
    )

    query = np.array([
        [1.0, 0.0]
    ], dtype="float32")

    scores, indices = search_similar_projects(
        index,
        query,
        top_k=2
    )

    assert scores.shape == (1, 2)
    assert indices.shape == (1, 2)

    print("✓ FAISS search")


def test_hybrid_similarity():

    semantic = 0.8
    title = 0.6
    domain = 1.0
    technology = 0.5

    score = calculate_hybrid_similarity(
        semantic,
        title,
        domain,
        technology
    )

    assert 0 <= score <= 1

    print("✓ Hybrid similarity")


def test_individual_similarity_functions():

    title_score = calculate_title_similarity(
        "AI Attendance System",
        "Smart Attendance System"
    )

    domain_score = calculate_domain_similarity(
        "Education",
        "Education"
    )

    technology_score = calculate_technology_similarity(
        "Python, OpenCV",
        "Python, OpenCV, Flask"
    )

    assert 0 <= title_score <= 1
    assert domain_score == 1.0
    assert 0 <= technology_score <= 1

    print("✓ Individual similarity functions")


def test_risk_classifier():

    assert classify_risk(0.80) == "HIGH"
    assert classify_risk(0.60) == "MODERATE"
    assert classify_risk(0.30) == "LOW"

    print("✓ Risk classifier")


def test_explainability():

    submitted = {
        "title": "AI Attendance System",
        "description": "Attendance using facial recognition",
        "domain": "Education",
        "technologies": "Python, OpenCV"
    }

    existing = {
        "title": "Smart Attendance",
        "description": "Student attendance using face recognition",
        "domain": "Education",
        "technologies": "Python, OpenCV, Flask",
        "semantic_score": 0.90,
        "title_score": 0.60,
        "domain_score": 1.0,
        "technology_score": 0.66
    }

    result = explain_similarity(
        submitted,
        existing
    )

    assert "reasons" in result
    assert "technologies" in result

    print("✓ Explainability")


def test_innovation_gap():

    submitted = {
        "description": (
            "Automated student attendance "
            "using facial recognition"
        ),
        "technologies": "Python, OpenCV"
    }

    existing = {
        "description": (
            "Student attendance using "
            "QR code and web application"
        ),
        "technologies": "Python, Flask, MySQL"
    }

    result = analyze_innovation_gap(
        submitted,
        existing
    )

    assert "common_concepts" in result
    assert "unique_concepts" in result
    assert "technology_gaps" in result

    print("✓ Innovation gap")


def test_recommendations():

    submitted = {
        "title": "AI Attendance System",
        "description": "Facial recognition attendance",
        "domain": "Education",
        "technologies": "Python, OpenCV"
    }

    existing = {
        "title": "Smart Attendance",
        "description": "Face recognition attendance",
        "domain": "Education",
        "technologies": "Python, OpenCV, Flask",
        "semantic_score": 0.90,
        "title_score": 0.60,
        "hybrid_score": 0.85
    }

    gap = {
        "common_concepts": [
            "attendance",
            "recognition"
        ],
        "unique_concepts": [
            "facial"
        ],
        "technology_gaps": [
            "flask"
        ],
        "submitted_only_technologies": []
    }

    result = generate_recommendations(
        submitted,
        existing,
        gap
    )

    assert isinstance(result, list)
    assert len(result) > 0

    print("✓ Recommendations")


def test_complete_ai_pipeline():

    results = check_similarity(

        title="AI-Based Student Attendance System",

        description=(
            "An automated college attendance "
            "system that uses facial recognition "
            "to identify students and record "
            "their attendance."
        ),

        domain="Education",

        technologies=(
            "Python, OpenCV, Machine Learning"
        ),

        top_k=5
    )

    assert len(results) == 5

    assert "title" in results[0]
    assert "semantic_score" in results[0]
    assert "hybrid_score" in results[0]
    assert "risk" in results[0]
    assert "explanation" in results[0]
    assert "innovation_gap" in results[0]
    assert "recommendations" in results[0]

    print("✓ Complete AI pipeline")


if __name__ == "__main__":

    print()
    print("=" * 55)
    print("PROJECT DISCOVERY AI - TEST SUITE")
    print("=" * 55)
    print()

    test_embedding_generation()
    test_faiss_search()
    test_hybrid_similarity()
    test_individual_similarity_functions()
    test_risk_classifier()
    test_explainability()
    test_innovation_gap()
    test_recommendations()
    test_complete_ai_pipeline()

    print()
    print("=" * 55)
    print("ALL AI TESTS PASSED ✓")
    print("=" * 55)