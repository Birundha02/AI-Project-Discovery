"""
Evaluator for AI Project Similarity Engine.

Runs the existing `ai.similarity_engine.check_similarity` function against
controlled benchmark cases, matches by exact title (not arbitrary keyword heuristics),
calculates evaluation metrics, and persists outputs to CSV & JSON.
"""

import os
import csv
import json
from pathlib import Path
from typing import List, Dict, Any, Tuple

from ai.similarity_engine import check_similarity
from .evaluation_dataset import EVALUATION_CASES
from .metrics import calculate_metrics

# Base directory for storing evaluation outputs
RESULTS_DIR = Path(__file__).resolve().parent / "results"


def normalize_title(title: str) -> str:
    """Normalize a project title for exact string matching."""
    return str(title).strip().lower()


def evaluate_single_case(case: Dict[str, Any], top_k: int = 5) -> Dict[str, Any]:
    """
    Evaluates a single benchmark case using `check_similarity`.
    Determines retrieval rank and category agreement based on exact title matching.
    """
    query = case["query"]
    expected_title = case["expected_project"]
    expected_risk = case["expected_risk"]
    norm_expected = normalize_title(expected_title)

    results = check_similarity(
        title=query["title"],
        description=query["description"],
        domain=query["domain"],
        technologies=query["technologies"],
        top_k=top_k
    )

    retrieved = False
    rank = None
    hybrid_score = None
    semantic_score = None
    title_score = None
    domain_score = None
    technology_score = None
    predicted_risk = None

    for idx, r in enumerate(results, start=1):
        if normalize_title(r.get("title", "")) == norm_expected:
            retrieved = True
            rank = idx
            hybrid_score = float(r.get("hybrid_score", 0.0))
            semantic_score = float(r.get("semantic_score", 0.0))
            title_score = float(r.get("title_score", 0.0))
            domain_score = float(r.get("domain_score", 0.0))
            technology_score = float(r.get("technology_score", 0.0))
            predicted_risk = str(r.get("risk", ""))
            break

    category_agreement = (predicted_risk == expected_risk) if retrieved else False

    return {
        "case_id": case.get("id"),
        "case_name": case.get("name"),
        "query_title": query["title"],
        "query_domain": query["domain"],
        "expected_project": expected_title,
        "expected_risk": expected_risk,
        "retrieved": retrieved,
        "rank": rank,
        "top1": (rank == 1) if rank is not None else False,
        "top3": (1 <= rank <= 3) if rank is not None else False,
        "top5": (1 <= rank <= 5) if rank is not None else False,
        "hybrid_score": hybrid_score,
        "semantic_score": semantic_score,
        "title_score": title_score,
        "domain_score": domain_score,
        "technology_score": technology_score,
        "predicted_risk": predicted_risk,
        "category_agreement": category_agreement
    }


def save_results(case_results: List[Dict[str, Any]], summary_metrics: Dict[str, Any]) -> Tuple[Path, Path]:
    """
    Saves evaluation results to CSV and JSON files in `evaluation/results/`.
    """
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    csv_path = RESULTS_DIR / "evaluation_results.csv"
    json_path = RESULTS_DIR / "evaluation_summary.json"

    # 1. Write CSV
    fieldnames = [
        "case_id",
        "case_name",
        "query_title",
        "query_domain",
        "expected_project",
        "expected_risk",
        "retrieved",
        "rank",
        "hybrid_score",
        "semantic_score",
        "title_score",
        "domain_score",
        "technology_score",
        "predicted_risk",
        "category_agreement"
    ]

    with open(csv_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        for c in case_results:
            writer.writerow(c)

    # 2. Write JSON
    summary_data = {
        "metadata": {
            "evaluation_type": "AI Project Similarity Engine Retrieval Evaluation",
            "model": "all-MiniLM-L6-v2 (Sentence-BERT) + FAISS",
            "notice": (
                "Expected similarity categories are manually defined prototype evaluation "
                "labels for research benchmarking, NOT validated plagiarism ground truth."
            )
        },
        "metrics": summary_metrics,
        "detailed_results": case_results
    }

    with open(json_path, mode="w", encoding="utf-8") as f:
        json.dump(summary_data, f, indent=4)

    return csv_path, json_path


def print_evaluation_report(case_results: List[Dict[str, Any]], summary: Dict[str, Any]) -> None:
    """
    Prints a clean, academic terminal report.
    """
    print()
    print("=" * 64)
    print("AI PROJECT SIMILARITY ENGINE EVALUATION")
    print("=" * 64)
    print()
    print(f"{'Case':<5} {'Expected Project':<35} {'Rank':<5} {'Score':<7} {'Risk':<8}")
    print("-" * 64)

    for c in case_results:
        exp_proj = c["expected_project"]
        if len(exp_proj) > 33:
            exp_proj = exp_proj[:30] + "..."

        rank_str = str(c["rank"]) if c["rank"] is not None else "-"
        score_str = f"{c['hybrid_score']:.4f}" if c["hybrid_score"] is not None else "-"
        risk_str = str(c["predicted_risk"]) if c["predicted_risk"] is not None else "-"

        print(f"{c['case_id']:<5} {exp_proj:<35} {rank_str:<5} {score_str:<7} {risk_str:<8}")

    print("-" * 64)
    print(f"{'Top-1 Accuracy':<23} : {summary['top1_accuracy']:.2f}%")
    print(f"{'Top-3 Accuracy':<23} : {summary['top3_accuracy']:.2f}%")
    print(f"{'Top-5 Accuracy':<23} : {summary['top5_accuracy']:.2f}%")
    print(f"{'Retrieval Coverage':<23} : {summary['retrieval_coverage']:.2f}%")
    print(f"{'Mean Reciprocal Rank':<23} : {summary['mean_reciprocal_rank']:.4f}")
    print(f"{'Mean Retrieved Rank':<23} : {summary['mean_retrieved_rank']:.2f}")
    print(f"{'Mean Hybrid Score':<23} : {summary['mean_hybrid_score']:.4f}")
    print(f"{'Category Agreement':<23} : {summary['category_agreement']:.2f}%")
    print("=" * 64)
    print()


def run_evaluation(save_to_disk: bool = True, print_report: bool = True) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    """
    Executes the full evaluation over all benchmark cases in `EVALUATION_CASES`.
    """
    case_results = []
    for case in EVALUATION_CASES:
        res = evaluate_single_case(case)
        case_results.append(res)

    summary_metrics = calculate_metrics(case_results)

    if save_to_disk:
        save_results(case_results, summary_metrics)

    if print_report:
        print_evaluation_report(case_results, summary_metrics)

    return case_results, summary_metrics


if __name__ == "__main__":
    run_evaluation()
