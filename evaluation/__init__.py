# Evaluation package for AI Project Similarity Engine
from .evaluation_dataset import EVALUATION_CASES
from .evaluator import run_evaluation
from .metrics import calculate_metrics

__all__ = [
    "EVALUATION_CASES",
    "run_evaluation",
    "calculate_metrics",
]
