import pandas as pd

from pathlib import Path

from .db import get_connection, initialize_database


# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# CSV file
CSV_PATH = BASE_DIR / "data" / "projects.csv"


def seed_projects():

    # Make sure the database exists
    initialize_database()

    # Read CSV
    projects = pd.read_csv(CSV_PATH)

    connection = get_connection()

    cursor = connection.cursor()

    # Clear existing projects
    cursor.execute(
        "DELETE FROM projects"
    )

    # Reset SQLite ID counter
    cursor.execute(
        "DELETE FROM sqlite_sequence WHERE name='projects'"
    )

    # Insert projects
    for _, project in projects.iterrows():

        cursor.execute(
            """
            INSERT INTO projects
            (
                title,
                description,
                domain,
                technologies
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                str(project["title"]),
                str(project["description"]),
                str(project["domain"]),
                str(project["technologies"])
            )
        )

    connection.commit()

    connection.close()

    print(
        f"Successfully inserted "
        f"{len(projects)} projects."
    )


if __name__ == "__main__":
    seed_projects()