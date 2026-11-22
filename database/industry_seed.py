from .db import initialize_database
from .industry_models import add_industry


def seed_industries():
    initialize_database()

    industries = [
        (
            "Healthcare Technology",
            "Organizations developing digital healthcare and medical technology solutions.",
            "Artificial Intelligence, Healthcare, Data Science",
            "Healthcare AI, patient support systems, medical analytics",
            "Healthcare chatbots, disease prediction, hospital management"
        ),
        (
            "Agricultural Technology",
            "Organizations working on technology-based solutions for agriculture and farming.",
            "Artificial Intelligence, IoT, Agriculture",
            "Smart farming, crop monitoring, agricultural automation",
            "Crop disease detection, soil monitoring, smart irrigation"
        ),
        (
            "Education Technology",
            "Organizations developing digital tools and platforms for education and learning.",
            "Education, Artificial Intelligence, Web Development",
            "Learning platforms, student analytics, academic automation",
            "Student performance prediction, online learning, attendance systems"
        ),
        (
            "Financial Technology",
            "Organizations developing software and AI solutions for financial services.",
            "Artificial Intelligence, Data Science, Cybersecurity",
            "Fraud detection, financial analytics, digital services",
            "Fraud detection, financial prediction, customer support systems"
        ),
        (
            "Environmental Technology",
            "Organizations using technology to address environmental and sustainability challenges.",
            "IoT, Artificial Intelligence, Environment",
            "Waste management, energy monitoring, environmental monitoring",
            "Smart waste management, energy monitoring, pollution monitoring"
        )
    ]

    for industry in industries:
        add_industry(
            name=industry[0],
            description=industry[1],
            domains=industry[2],
            opportunities=industry[3],
            use_cases=industry[4]
        )

    print(
        f"Successfully inserted {len(industries)} industries."
    )


if __name__ == "__main__":
    seed_industries()