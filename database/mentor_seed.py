from .db import initialize_database
from .mentor_models import add_mentor


def seed_mentors():
    initialize_database()

    mentors = [
        (
            "Dr. Arun Kumar",
            "arun.kumar@college.edu",
            "Artificial Intelligence, Machine Learning",
            "Computer Science"
        ),
        (
            "Dr. Priya Sharma",
            "priya.sharma@college.edu",
            "Data Science, Python",
            "Information Technology"
        ),
        (
            "Mr. Karthik Raj",
            "karthik.raj@college.edu",
            "Web Development, Cloud Computing",
            "Information Technology"
        ),
        (
            "Dr. Meena Devi",
            "meena.devi@college.edu",
            "IoT, Embedded Systems",
            "Electronics"
        )
    ]

    for mentor in mentors:
        add_mentor(
            name=mentor[0],
            email=mentor[1],
            expertise=mentor[2],
            department=mentor[3]
        )

    print(f"Successfully inserted {len(mentors)} mentors.")


if __name__ == "__main__":
    seed_mentors()