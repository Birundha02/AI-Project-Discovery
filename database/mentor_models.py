from .db import get_connection


def add_mentor(name, email, expertise, department):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO mentors
        (name, email, expertise, department)
        VALUES (?, ?, ?, ?)
    """, (
        name,
        email,
        expertise,
        department
    ))

    mentor_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return mentor_id


def get_all_mentors():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM mentors
        ORDER BY id
    """)

    mentors = cursor.fetchall()

    connection.close()

    return [dict(mentor) for mentor in mentors]


def add_mentorship_request(
    student_name,
    student_email,
    mentor_id,
    message
):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO mentorship_requests
        (student_name, student_email, mentor_id, message)
        VALUES (?, ?, ?, ?)
    """, (
        student_name,
        student_email,
        mentor_id,
        message
    ))

    request_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return request_id