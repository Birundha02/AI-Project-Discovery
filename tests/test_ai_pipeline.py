"""
Integration test for the Complete AI Pipeline.
Tests query processing, FAISS retrieval, hybrid scoring, explainability,
innovation gap analysis, and AI recommendations.
"""

from ai.similarity_engine import check_similarity


def test_ai_pipeline_end_to_end():
    print("=" * 60)
    print("AI PIPELINE INTEGRATION TEST")
    print("=" * 60)

    title = "AI-Driven Smart Attendance Biometric System"
    description = (
        "An automated attendance tracking platform using computer vision "
        "and facial recognition algorithms to verify student presence in lectures."
    )
    domain = "Education"
    technologies = "Python, OpenCV, Machine Learning, Deep Learning"

    results = check_similarity(
        title=title,
        description=description,
        domain=domain,
        technologies=technologies,
        top_k=5
    )

    # 1. Assert result count
    assert len(results) == 5, f"Expected 5 results, got {len(results)}"

    # 2. Check descending hybrid score sorting
    scores = [r["hybrid_score"] for r in results]
    assert scores == sorted(scores, reverse=True), "Results are not sorted by hybrid score descending"

    # 3. Check fields in top result
    top = results[0]
    expected_fields = [
        "id", "title", "description", "domain", "technologies",
        "semantic_score", "title_score", "domain_score", "technology_score",
        "hybrid_score", "risk", "explanation", "innovation_gap", "recommendations"
    ]
    for field in expected_fields:
        assert field in top, f"Missing field in top result: {field}"

    # 4. Check component scores are within [0, 1]
    assert 0.0 <= top["semantic_score"] <= 1.0
    assert 0.0 <= top["title_score"] <= 1.0
    assert 0.0 <= top["domain_score"] <= 1.0
    assert 0.0 <= top["technology_score"] <= 1.0
    assert 0.0 <= top["hybrid_score"] <= 1.0
    assert top["risk"] in ["HIGH", "MODERATE", "LOW"]

    # 5. Check explainability and recommendations structures
    assert isinstance(top["explanation"], dict)
    assert "reasons" in top["explanation"]
    assert isinstance(top["innovation_gap"], dict)
    assert "common_concepts" in top["innovation_gap"]
    assert isinstance(top["recommendations"], list)
    assert len(top["recommendations"]) > 0

    print(f"Top Matched Project : {top['title']}")
    print(f"Hybrid Score        : {top['hybrid_score']:.4f}")
    print(f"Similarity Risk     : {top['risk']}")
    print(f"Semantic Proximity  : {top['semantic_score']:.4f}")
    print(f"Domain Match Score  : {top['domain_score']:.4f}")
    print(f"Tech Stack Jaccard  : {top['technology_score']:.4f}")
    print("=" * 60)
    print("AI PIPELINE TESTS PASSED [OK]")


if __name__ == "__main__":
    test_ai_pipeline_end_to_end()
