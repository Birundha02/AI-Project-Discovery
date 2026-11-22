# ==========================================
# EXPLAINABLE SIMILARITY ANALYSIS
# ==========================================


def _technology_set(technologies):
    """
    Convert a comma-separated technology string
    into a normalized set.
    """

    return {
        item.strip().lower()
        for item in str(technologies).split(",")
        if item.strip()
    }


# ==========================================
# DOMAIN ANALYSIS
# ==========================================

def analyze_domain(
    submitted_project,
    existing_project
):
    """
    Explain whether both projects belong
    to the same domain.
    """

    submitted_domain = str(
        submitted_project.get("domain", "")
    ).strip()

    existing_domain = str(
        existing_project.get("domain", "")
    ).strip()

    if (
        submitted_domain
        and existing_domain
        and submitted_domain.lower()
        == existing_domain.lower()
    ):
        return {
            "same": True,
            "message": (
                f"Both projects belong to the "
                f"{submitted_domain} domain."
            )
        }

    return {
        "same": False,
        "message": (
            f"The submitted project belongs to "
            f"{submitted_domain}, while the existing "
            f"project belongs to {existing_domain}."
        )
    }


# ==========================================
# TECHNOLOGY ANALYSIS
# ==========================================

def analyze_technologies(
    submitted_project,
    existing_project
):
    """
    Identify common and different technologies.
    """

    submitted = _technology_set(
        submitted_project.get(
            "technologies",
            ""
        )
    )

    existing = _technology_set(
        existing_project.get(
            "technologies",
            ""
        )
    )

    common = sorted(
        submitted.intersection(existing)
    )

    submitted_only = sorted(
        submitted - existing
    )

    existing_only = sorted(
        existing - submitted
    )

    return {
        "common": common,
        "submitted_only": submitted_only,
        "existing_only": existing_only
    }


# ==========================================
# SCORE INTERPRETATION
# ==========================================

def interpret_score(score, metric_name):
    """
    Convert a similarity score into a
    human-readable explanation.
    """

    score = float(score)

    if score >= 0.75:

        level = "high"

    elif score >= 0.50:

        level = "moderate"

    else:

        level = "lower"

    return (
        f"{metric_name} similarity is "
        f"{level} ({score * 100:.2f}%)."
    )


# ==========================================
# COMPLETE EXPLANATION
# ==========================================

def explain_similarity(
    submitted_project,
    existing_project
):
    """
    Generate an explanation for why two
    projects received their similarity scores.
    """

    domain_analysis = analyze_domain(
        submitted_project,
        existing_project
    )

    technology_analysis = analyze_technologies(
        submitted_project,
        existing_project
    )

    semantic_score = existing_project.get(
        "semantic_score",
        0
    )

    title_score = existing_project.get(
        "title_score",
        0
    )

    domain_score = existing_project.get(
        "domain_score",
        0
    )

    technology_score = existing_project.get(
        "technology_score",
        0
    )

    reasons = []

    # --------------------------------------
    # Semantic explanation
    # --------------------------------------

    reasons.append(
        interpret_score(
            semantic_score,
            "Semantic"
        )
    )

    # --------------------------------------
    # Title explanation
    # --------------------------------------

    reasons.append(
        interpret_score(
            title_score,
            "Title"
        )
    )

    # --------------------------------------
    # Domain explanation
    # --------------------------------------

    reasons.append(
        domain_analysis["message"]
    )

    # --------------------------------------
    # Technology explanation
    # --------------------------------------

    if technology_analysis["common"]:

        reasons.append(
            "Common technologies include: "
            + ", ".join(
                technology_analysis["common"]
            )
            + "."
        )

    else:

        reasons.append(
            "No common technologies were "
            "identified."
        )

    return {

        "reasons": reasons,

        "domain": domain_analysis,

        "technologies": technology_analysis,

        "semantic_score": semantic_score,

        "title_score": title_score,

        "domain_score": domain_score,

        "technology_score": technology_score

    }