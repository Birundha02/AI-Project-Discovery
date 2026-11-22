# ==========================================
# AI PROJECT RECOMMENDATIONS
# ==========================================


def generate_recommendations(
    submitted_project,
    existing_project,
    innovation_gap
):
    """
    Generate rule-based recommendations using
    similarity and innovation-gap information.

    This is a prototype recommendation engine.
    """


    recommendations = []


    # ==========================================
    # READ DATA
    # ==========================================

    semantic_score = float(
        existing_project.get(
            "semantic_score",
            0
        )
    )

    title_score = float(
        existing_project.get(
            "title_score",
            0
        )
    )

    hybrid_score = float(
        existing_project.get(
            "hybrid_score",
            0
        )
    )


    common_concepts = innovation_gap.get(
        "common_concepts",
        []
    )

    unique_concepts = innovation_gap.get(
        "unique_concepts",
        []
    )

    technology_gaps = innovation_gap.get(
        "technology_gaps",
        []
    )

    submitted_only_technologies = (
        innovation_gap.get(
            "submitted_only_technologies",
            []
        )
    )


    # ==========================================
    # HIGH SEMANTIC SIMILARITY
    # ==========================================

    if semantic_score >= 0.75:

        recommendations.append(
            "Consider defining a clearly different "
            "problem scope, workflow, or target "
            "user group to reduce conceptual overlap."
        )


    elif semantic_score >= 0.50:

        recommendations.append(
            "Consider strengthening the unique "
            "problem context and functional scope "
            "of your proposed project."
        )


    # ==========================================
    # HIGH TITLE SIMILARITY
    # ==========================================

    if title_score >= 0.75:

        recommendations.append(
            "The project titles are highly related. "
            "Consider refining the project title so "
            "that it clearly communicates your "
            "distinctive objective."
        )


    elif title_score >= 0.50:

        recommendations.append(
            "The project titles share related concepts. "
            "Make the title more specific to the "
            "unique scope of your project."
        )


    # ==========================================
    # COMMON CONCEPTS
    # ==========================================

    if len(common_concepts) >= 5:

        recommendations.append(
            "Several core concepts overlap with the "
            "existing project. Consider introducing "
            "a distinct feature, workflow, or "
            "application context."
        )


    # ==========================================
    # UNIQUE CONCEPTS
    # ==========================================

    if unique_concepts:

        recommendations.append(
            "Your project contains concepts that are "
            "not prominent in the matched project. "
            "Consider developing these concepts "
            "further as part of your project's "
            "differentiation."
        )


    # ==========================================
    # TECHNOLOGY DIFFERENCES
    # ==========================================

    if technology_gaps:

        recommendations.append(
            "The matched project uses additional "
            "technologies such as "
            + ", ".join(
                technology_gaps[:5]
            )
            + ". Review whether any of these "
              "technologies are relevant to your "
              "problem before considering them."
        )


    # ==========================================
    # SUBMITTED-ONLY TECHNOLOGIES
    # ==========================================

    if submitted_only_technologies:

        recommendations.append(
            "Your project already uses technologies "
            "that differ from the matched project: "
            + ", ".join(
                submitted_only_technologies[:5]
            )
            + ". These differences can be "
              "highlighted in your project proposal."
        )


    # ==========================================
    # VERY HIGH HYBRID SIMILARITY
    # ==========================================

    if hybrid_score >= 0.75:

        recommendations.append(
            "Because the overall similarity is high, "
            "carefully review the project's core "
            "objective, features, and implementation "
            "approach before finalizing your proposal."
        )


    # ==========================================
    # DEFAULT
    # ==========================================

    if not recommendations:

        recommendations.append(
            "Continue refining the project scope, "
            "features, technologies, and problem "
            "statement to clearly communicate its "
            "distinctive contribution."
        )


    return recommendations