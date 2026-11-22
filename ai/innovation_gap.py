import re


# ==========================================
# TEXT TOKENIZATION
# ==========================================

def tokenize(text):
    """
    Convert text into a set of normalized words.

    Very common short words are ignored.
    """

    words = re.findall(
        r"\b[a-zA-Z]{3,}\b",
        str(text).lower()
    )

    stop_words = {
        "the",
        "and",
        "for",
        "with",
        "that",
        "this",
        "using",
        "from",
        "into",
        "based",
        "system",
        "project"
    }

    return {
        word
        for word in words
        if word not in stop_words
    }


# ==========================================
# COMMON CONCEPTS
# ==========================================

def find_common_concepts(
    description1,
    description2
):
    """
    Find concepts appearing in both
    project descriptions.
    """

    words1 = tokenize(description1)

    words2 = tokenize(description2)

    common = words1.intersection(words2)

    return sorted(common)


# ==========================================
# UNIQUE CONCEPTS
# ==========================================

def find_unique_concepts(
    description1,
    description2
):
    """
    Find concepts present in the submitted
    project but not in the existing project.
    """

    words1 = tokenize(description1)

    words2 = tokenize(description2)

    unique = words1 - words2

    return sorted(unique)


# ==========================================
# TECHNOLOGY SET
# ==========================================

def technology_set(technologies):

    return {
        item.strip().lower()
        for item in str(
            technologies
        ).split(",")
        if item.strip()
    }


# ==========================================
# TECHNOLOGY GAPS
# ==========================================

def find_technology_gaps(
    submitted_technologies,
    existing_technologies
):
    """
    Identify technologies used by the
    existing project but not by the
    submitted project.
    """

    submitted = technology_set(
        submitted_technologies
    )

    existing = technology_set(
        existing_technologies
    )

    return sorted(
        existing - submitted
    )


# ==========================================
# NEW TECHNOLOGIES
# ==========================================

def find_new_technology_options(
    submitted_technologies,
    existing_technologies
):
    """
    Identify technologies present in the
    submitted project but not in the
    existing project.
    """

    submitted = technology_set(
        submitted_technologies
    )

    existing = technology_set(
        existing_technologies
    )

    return sorted(
        submitted - existing
    )


# ==========================================
# INNOVATION GAP ANALYSIS
# ==========================================

def analyze_innovation_gap(
    submitted_project,
    existing_project
):
    """
    Compare two projects and return
    structured innovation-gap information.
    """

    submitted_description = (
        submitted_project.get(
            "description",
            ""
        )
    )

    existing_description = (
        existing_project.get(
            "description",
            ""
        )
    )

    submitted_technologies = (
        submitted_project.get(
            "technologies",
            ""
        )
    )

    existing_technologies = (
        existing_project.get(
            "technologies",
            ""
        )
    )


    # --------------------------------------
    # Common concepts
    # --------------------------------------

    common_concepts = find_common_concepts(
        submitted_description,
        existing_description
    )


    # --------------------------------------
    # Unique concepts
    # --------------------------------------

    unique_concepts = find_unique_concepts(
        submitted_description,
        existing_description
    )


    # --------------------------------------
    # Technology gaps
    # --------------------------------------

    technology_gaps = find_technology_gaps(
        submitted_technologies,
        existing_technologies
    )


    # --------------------------------------
    # Submitted-only technologies
    # --------------------------------------

    new_technology_options = (
        find_new_technology_options(
            submitted_technologies,
            existing_technologies
        )
    )


    return {

        "common_concepts":
            common_concepts[:20],

        "unique_concepts":
            unique_concepts[:20],

        "technology_gaps":
            technology_gaps,

        "submitted_only_technologies":
            new_technology_options

    }