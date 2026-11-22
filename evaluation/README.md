# AI Project Similarity Engine Evaluation Module

This module provides a rigorous, controlled evaluation framework to assess the retrieval accuracy, ranking efficacy, and risk categorization consistency of the AI Project Similarity Engine.

---

## ⚠️ Academic Disclaimer & Ground Truth Notice
- The expected matching projects and similarity categories in this evaluation suite are **manually curated benchmark labels** designed solely to test the mathematical retrieval capabilities of this academic prototype.
- They **DO NOT** represent scientifically validated ground truth or legal determinations.
- High semantic similarity indicates conceptual and technical proximity. The system **does NOT assert that high similarity proves plagiarism, copying, or intellectual theft**.

---

## 📊 Evaluation Metrics

1. **Top-1 Retrieval Accuracy**: Percentage of test queries where the target counterpart project is returned at rank 1.
2. **Top-3 Retrieval Accuracy**: Percentage of test queries where the target counterpart project appears within ranks 1 to 3.
3. **Top-5 Retrieval Accuracy**: Percentage of test queries where the target counterpart project appears within the top-5 candidates.
4. **Retrieval Coverage**: Proportion of evaluation cases where the target project is successfully retrieved within top-K.
5. **Mean Reciprocal Rank (MRR)**: Average of reciprocal ranks ($\frac{1}{\text{rank}}$) across all test queries, providing a standard information retrieval measure of ranking quality.
6. **Mean Retrieved Rank**: Average rank position among cases where the target project was found.
7. **Mean Hybrid Similarity Score**: Average multi-factor similarity score computed for the expected counterpart projects.
8. **Category Agreement**: Rate at which the prototype's classified risk category (HIGH / MODERATE / LOW) matches the manually defined benchmark expectation.

---

## 🚀 Running the Evaluation

To run the standalone evaluation and generate results:

```bash
python -m evaluation.evaluator
```

Or execute via the test suite:

```bash
python -m tests.test_evaluation
```

### Generated Result Files
- Detailed per-case outputs: `evaluation/results/evaluation_results.csv`
- Aggregate summary metrics & metadata: `evaluation/results/evaluation_summary.json`
