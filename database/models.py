from .db import get_connection


def get_all_projects():
    """Fetch all projects from the database."""
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM projects
        ORDER BY id
    """)

    projects = cursor.fetchall()
    connection.close()

    return [dict(project) for project in projects]


def add_project(title, description, domain, technologies):
    """Add a new project to the database."""
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO projects
        (title, description, domain, technologies)
        VALUES (?, ?, ?, ?)
    """, (
        title,
        description,
        domain,
        technologies
    ))

    project_id = cursor.lastrowid
    connection.commit()
    connection.close()

    return project_id
