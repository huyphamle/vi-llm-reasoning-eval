"""
Lightweight evaluation utilities for computing factual accuracy,
hallucination rates, and Cohen's kappa for human-vs-LLM rubric alignment.
"""

from typing import List, Dict


def compute_error_distribution(records: List[Dict[str, str]]) -> Dict[str, float]:
    """Calculate proportion of each error taxonomy label (E1-E4)."""
    total = len(records)
    if total == 0:
        return {}
    counts: Dict[str, int] = {}
    for row in records:
        label = row.get("error_label", "NONE")
        counts[label] = counts.get(label, 0) + 1
    return {k: round(v / total, 4) for k, v in counts.items()}


def cohens_kappa(rater_a: List[str], rater_b: List[str]) -> float:
    """Compute unweighted Cohen's kappa between two annotators."""
    if len(rater_a) != len(rater_b) or not rater_a:
        raise ValueError("Annotation lists must be non-empty and equal length.")

    n = len(rater_a)
    labels = sorted(set(rater_a) | set(rater_b))
    observed_agree = sum(a == b for a, b in zip(rater_a, rater_b)) / n

    expected_agree = 0.0
    for label in labels:
        p_a = rater_a.count(label) / n
        p_b = rater_b.count(label) / n
        expected_agree += p_a * p_b

    if expected_agree == 1.0:
        return 1.0
    return round((observed_agree - expected_agree) / (1.0 - expected_agree), 4)
