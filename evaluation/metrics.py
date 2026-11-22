"""
Metric Calculations for AI Project Similarity Engine Evaluation.

Metrics computed:
- Top-1 Retrieval Accuracy (%)
- Top-3 Retrieval Accuracy (%)
- Top-5 Retrieval Accuracy (%)
- Retrieval Coverage (%)
- Mean Reciprocal Rank (MRR, [0.0 - 1.0])
- Mean Retrieved Rank
- Mean Hybrid Similarity Score ([0.0 - 1.0])
- Category Agreement (%)
"""

from typing import List, Dict, Any


def calculate_metrics(case_results: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Computes overall summary evaluation metrics from individual case outputs.
    Guarantees no NaN values are produced.
    """
    total_cases = len(case_results)
    if total_cases == 0:
        return {
            "total_cases": 0,
            "retrieved_cases": 0,
            "top1_cases": 0,
            "top3_cases": 0,
            "top5_cases": 0,
            "category_matches": 0,
            "top1_accuracy": 0.0,
            "top3_accuracy": 0.0,
            "top5_accuracy": 0.0,
            "retrieval_coverage": 0.0,
            "mean_reciprocal_rank": 0.0,
            "mean_retrieved_rank": 0.0,
            "mean_hybrid_score": 0.0,
            "category_agreement": 0.0
        }

    retrieved_cases = sum(1 for c in case_results if c.get("retrieved", False))
    top1_cases = sum(1 for c in case_results if c.get("rank") == 1)
    top3_cases = sum(1 for c in case_results if c.get("rank") is not None and 1 <= c["rank"] <= 3)
    top5_cases = sum(1 for c in case_results if c.get("rank") is not None and 1 <= c["rank"] <= 5)
    category_matches = sum(1 for c in case_results if c.get("category_agreement", False))

    # Reciprocal ranks: 1 / rank if retrieved, else 0.0
    reciprocal_ranks = [
        (1.0 / c["rank"]) if (c.get("retrieved") and c.get("rank")) else 0.0
        for c in case_results
    ]
    mrr = sum(reciprocal_ranks) / total_cases

    # Mean retrieved rank among retrieved cases
    retrieved_ranks = [c["rank"] for c in case_results if c.get("retrieved") and c.get("rank")]
    mean_retrieved_rank = (sum(retrieved_ranks) / len(retrieved_ranks)) if retrieved_ranks else 0.0

    # Mean hybrid score among cases where score is available
    retrieved_scores = [c["hybrid_score"] for c in case_results if c.get("hybrid_score") is not None]
    mean_hybrid_score = (sum(retrieved_scores) / len(retrieved_scores)) if retrieved_scores else 0.0

    top1_accuracy = (top1_cases / total_cases) * 100.0
    top3_accuracy = (top3_cases / total_cases) * 100.0
    top5_accuracy = (top5_cases / total_cases) * 100.0
    retrieval_coverage = (retrieved_cases / total_cases) * 100.0
    category_agreement = (category_matches / total_cases) * 100.0

    return {
        "total_cases": total_cases,
        "retrieved_cases": retrieved_cases,
        "top1_cases": top1_cases,
        "top3_cases": top3_cases,
        "top5_cases": top5_cases,
        "category_matches": category_matches,
        "top1_accuracy": round(top1_accuracy, 2),
        "top3_accuracy": round(top3_accuracy, 2),
        "top5_accuracy": round(top5_accuracy, 2),
        "retrieval_coverage": round(retrieval_coverage, 2),
        "mean_reciprocal_rank": round(mrr, 4),
        "mean_retrieved_rank": round(mean_retrieved_rank, 2),
        "mean_hybrid_score": round(mean_hybrid_score, 4),
        "category_agreement": round(category_agreement, 2)
    }
