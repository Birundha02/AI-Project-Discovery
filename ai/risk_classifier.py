from .config import (
    HIGH_RISK_THRESHOLD,
    MODERATE_RISK_THRESHOLD
)


def classify_risk(score):
    """
    Classify a hybrid similarity score
    into a prototype similarity-risk level.
    """

    score = float(score)

    if score >= HIGH_RISK_THRESHOLD:
        return "HIGH"

    elif score >= MODERATE_RISK_THRESHOLD:
        return "MODERATE"

    return "LOW"