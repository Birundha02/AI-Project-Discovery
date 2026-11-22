from .db import get_connection


def add_public_problem(
    name,
    email,
    title,
    description,
    domain
):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO public_problems
        (name, email, title, description, domain)
        VALUES (?, ?, ?, ?, ?)
    """, (
        name,
        email,
        title,
        description,
        domain
    ))

    problem_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return problem_id


def get_all_public_problems():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM public_problems
        ORDER BY id DESC
    """)

    problems = cursor.fetchall()

    connection.close()

    return [dict(problem) for problem in problems]