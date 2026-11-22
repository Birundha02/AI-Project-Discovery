"""
Evaluation of the AI Project Similarity Engine.

This evaluation uses manually selected project pairs from the
current project repository.

Important:
The expected similarity levels below are evaluation labels
defined for this prototype. They are not plagiarism ground truth
and should not be presented as scientifically validated labels.
"""

from statistics import mean

from ai.similarity_engine import check_similarity


# ============================================================
# EVALUATION CASES
# ============================================================
#
# Each case contains:
#   - A new project query
#   - The existing project we expect to retrieve
#   - An expected similarity category
#
# The existing project titles are taken from the current
# project repository.
# ============================================================

EVALUATION_CASES = [

    {
        "name": "Face Recognition Attendance",
        "query": {
            "title": "AI Based Student Attendance System",
            "description": (
                "A smart student attendance system that uses "
                "facial recognition to automatically identify "
                "students and record attendance."
            ),
            "domain": "Education",
            "technologies": (
                "Python, Machine Learning, Computer Vision"
            )
        },
        "expected_project": "Smart Attendance Using Face Recognition",
        "expected_risk": "HIGH"
    },

    {
        "name": "QR Attendance",
        "query": {
            "title": "QR Based Student Attendance Platform",
            "description": (
                "A digital attendance system that allows students "
                "to record attendance using QR codes and provides "
                "automated attendance tracking."
            ),
            "domain": "Education",
            "technologies": (
                "Python, Web Development, QR Code"
            )
        },
        "expected_project": "QR Based Student Attendance",
        "expected_risk": "HIGH"
    },

    {
        "name": "Crop Health Monitoring",
        "query": {
            "title": "AI Crop Health Monitoring System",
            "description": (
                "An intelligent agriculture system that monitors "
                "crop conditions and uses artificial intelligence "
                "to identify crop health problems at an early stage."
            ),
            "domain": "Agriculture",
            "technologies": (
                "Python, Machine Learning, Computer Vision"
            )
        },
        "expected_project": "Crop Disease Detection",
        "expected_risk": "MODERATE"
    },

    {
        "name": "Healthcare AI Assistant",
        "query": {
            "title": "AI Medical Assistance Platform",
            "description": (
                "An artificial intelligence platform that provides "
                "digital assistance to users for healthcare-related "
                "queries and medical information."
            ),
            "domain": "Healthcare",
            "technologies": (
                "Python, Machine Learning, Natural Language Processing"
            )
        },
        "expected_project": "AI Healthcare Chatbot",
        "expected_risk": "HIGH"
    },

    {
        "name": "Energy Monitoring",
        "query": {
            "title": "Smart Renewable Energy Monitoring",
            "description": (
                "A smart system for monitoring electricity generation "
                "and energy consumption using sensors and data analytics "
                "to improve energy efficiency."
            ),
            "domain": "Energy",
            "technologies": (
                "IoT, Python, Data Analytics"
            )
        },
        "expected_project": "Smart Energy Monitoring",
        "expected_risk": "HIGH"
    },

    {
        "name": "Waste Collection",
        "query": {
            "title": "Smart Waste Collection System",
            "description": (
                "An IoT-based waste management system that monitors "
                "waste levels and helps optimize waste collection "
                "activities."
            ),
            "domain": "Environment",
            "technologies": (
                "IoT, Python, Machine Learning"
            )
        },
        "expected_project": "Smart Waste Management",
        "expected_risk": "HIGH"
    },

    {
        "name": "Student Performance",
        "query": {
            "title": "Intelligent Student Academic Prediction",
            "description": (
                "A machine learning system that analyzes student "
                "academic information and predicts future academic "
                "performance to identify students who may need support."
            ),
            "domain": "Education",
            "technologies": (
                "Python, Machine Learning, Data Analytics"
            )
        },
        "expected_project": "Student Performance Prediction",
        "expected_risk": "HIGH"
    },

    {
        "name": "Online Examination",
        "query": {
            "title": "Secure Online Examination System",
            "description": (
                "An online examination platform that uses automated "
                "monitoring techniques to improve examination security "
                "and detect suspicious student activity."
            ),
            "domain": "Education",
            "technologies": (
                "Python, Machine Learning, Computer Vision"
            )
        },
        "expected_project": "Online Exam Proctoring System",
        "expected_risk": "MODERATE"
    },

    {
        "name": "Fake News Detection",
        "query": {
            "title": "Automated News Verification System",
            "description": (
                "An artificial intelligence system that analyzes "
                "online news content and identifies potentially "
                "false or misleading information."
            ),
            "domain": "Information Technology",
            "technologies": (
                "Python, Machine Learning, Natural Language Processing"
            )
        },
        "expected_project": "Fake News Detection",
        "expected_risk": "HIGH"
    },

    {
        "name": "AI Resume Screening",
        "query": {
            "title": "Intelligent Recruitment Screening System",
            "description": (
                "An AI-powered recruitment system that analyzes "
                "candidate resumes and helps organizations identify "
                "suitable candidates based on job requirements."
            ),
            "domain": "Human Resources",
            "technologies": (
                "Python, Machine Learning, Natural Language Processing"
            )
        },
        "expected_project": "AI Resume Screening",
        "expected_risk": "HIGH"
    }
]


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def normalize_title(title):
    """Normalize a project title for comparison."""

    return (
        str(title)
        .strip()
        .lower()
    )


def find_project_result(results, expected_title):
    """
    Find the expected project inside the returned results.

    Returns:
        (result, rank)
    """

    expected_title = normalize_title(expected_title)

    for rank, result in enumerate(results, start=1):

        result_title = normalize_title(
            result["title"]
        )

        if result_title == expected_title:
            return result, rank

    return None, None


# ============================================================
# RUN EVALUATION
# ============================================================

def run_evaluation():

    print()
    print("=" * 90)
    print("AI PROJECT SIMILARITY ENGINE EVALUATION")
    print("=" * 90)
    print()

    total_cases = len(EVALUATION_CASES)

    retrieved_cases = 0
    top1_cases = 0
    top3_cases = 0
    top5_cases = 0
    category_matches = 0

    scores = []
    ranks = []

    detailed_results = []

    # --------------------------------------------------------
    # Execute each evaluation case
    # --------------------------------------------------------

    for number, case in enumerate(
        EVALUATION_CASES,
        start=1
    ):

        query = case["query"]

        print("-" * 90)
        print(f"CASE {number}: {case['name']}")
        print("-" * 90)

        print(
            f"Input Project      : "
            f"{query['title']}"
        )

        print(
            f"Expected Project   : "
            f"{case['expected_project']}"
        )

        print(
            f"Expected Category  : "
            f"{case['expected_risk']}"
        )

        try:

            results = check_similarity(
                title=query["title"],
                description=query["description"],
                domain=query["domain"],
                technologies=query["technologies"],
                top_k=5
            )

        except Exception as error:

            print(
                f"ERROR              : "
                f"{error}"
            )

            detailed_results.append({
                "case": number,
                "retrieved": False,
                "rank": None,
                "score": None,
                "predicted": None
            })

            print()
            continue

        expected_result, rank = find_project_result(
            results,
            case["expected_project"]
        )

        # ----------------------------------------------------
        # Expected project was retrieved
        # ----------------------------------------------------

        if expected_result is not None:

            retrieved_cases += 1

            score = float(
                expected_result["hybrid_score"]
            )

            predicted = expected_result["risk"]

            scores.append(score)
            ranks.append(rank)

            if rank == 1:
                top1_cases += 1

            if rank <= 3:
                top3_cases += 1

            if rank <= 5:
                top5_cases += 1

            if predicted == case["expected_risk"]:
                category_matches += 1

            print(
                f"Retrieved Rank     : "
                f"{rank}"
            )

            print(
                f"Hybrid Score       : "
                f"{score:.4f}"
            )

            print(
                f"Predicted Category : "
                f"{predicted}"
            )

            if predicted == case["expected_risk"]:

                print(
                    "Category Evaluation: PASS"
                )

            else:

                print(
                    "Category Evaluation: DIFFERENT"
                )

            detailed_results.append({
                "case": number,
                "retrieved": True,
                "rank": rank,
                "score": score,
                "predicted": predicted
            })

        else:

            print(
                "Retrieved Rank     : "
                "NOT FOUND IN TOP-5"
            )

            detailed_results.append({
                "case": number,
                "retrieved": False,
                "rank": None,
                "score": None,
                "predicted": None
            })

        # ----------------------------------------------------
        # Display top results
        # ----------------------------------------------------

        print()
        print("Top Retrieved Projects:")

        for result_rank, result in enumerate(
            results,
            start=1
        ):

            print(
                f"  {result_rank}. "
                f"{result['title']} "
                f"| Score: "
                f"{result['hybrid_score']:.4f} "
                f"| Risk: "
                f"{result['risk']}"
            )

        print()


    # ========================================================
    # METRICS
    # ========================================================

    retrieval_coverage = (
        retrieved_cases / total_cases
    ) * 100

    top1_accuracy = (
        top1_cases / total_cases
    ) * 100

    top3_accuracy = (
        top3_cases / total_cases
    ) * 100

    top5_accuracy = (
        top5_cases / total_cases
    ) * 100

    category_agreement = (
        category_matches / total_cases
    ) * 100

    if scores:
        mean_score = mean(scores)
    else:
        mean_score = 0.0

    if ranks:
        mean_rank = mean(ranks)
    else:
        mean_rank = 0.0


    # ========================================================
    # FINAL SUMMARY
    # ========================================================

    print()
    print("=" * 90)
    print("EVALUATION SUMMARY")
    print("=" * 90)

    print(
        f"Total Evaluation Cases : "
        f"{total_cases}"
    )

    print(
        f"Projects Retrieved     : "
        f"{retrieved_cases}/{total_cases}"
    )

    print(
        f"Top-1 Retrieval        : "
        f"{top1_cases}/{total_cases} "
        f"({top1_accuracy:.2f}%)"
    )

    print(
        f"Top-3 Retrieval        : "
        f"{top3_cases}/{total_cases} "
        f"({top3_accuracy:.2f}%)"
    )

    print(
        f"Top-5 Retrieval        : "
        f"{top5_cases}/{total_cases} "
        f"({top5_accuracy:.2f}%)"
    )

    print(
        f"Retrieval Coverage     : "
        f"{retrieval_coverage:.2f}%"
    )

    print(
        f"Mean Retrieved Rank    : "
        f"{mean_rank:.2f}"
    )

    print(
        f"Mean Hybrid Score      : "
        f"{mean_score:.4f}"
    )

    print(
        f"Category Agreement     : "
        f"{category_matches}/{total_cases} "
        f"({category_agreement:.2f}%)"
    )

    print("=" * 90)


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":
    run_evaluation()