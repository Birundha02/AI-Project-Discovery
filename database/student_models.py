import json
import sqlite3
from .db import get_connection


def create_student(full_name, email, password_hash):
    """
    Register a new student with hashed password.
    Returns the created student ID or None if email already exists.
    """
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO students (full_name, email, password_hash)
            VALUES (?, ?, ?)
        """, (full_name.strip(), email.strip().lower(), password_hash))
        student_id = cursor.lastrowid
        connection.commit()
        return student_id
    except sqlite3.IntegrityError:
        return None
    finally:
        connection.close()


def get_student_by_email(email):
    """
    Fetch a student by their email address (case-insensitive).
    """
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM students
        WHERE LOWER(email) = LOWER(?)
    """, (email.strip(),))

    student = cursor.fetchone()
    connection.close()

    if student:
        return dict(student)
    return None


def get_student_by_id(student_id):
    """
    Fetch a student by their ID.
    """
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, full_name, email, created_at
        FROM students
        WHERE id = ?
    """, (student_id,))

    student = cursor.fetchone()
    connection.close()

    if student:
        return dict(student)
    return None


def save_student_analysis(
    student_id,
    title,
    domain,
    technologies,
    description,
    hybrid_score,
    risk_level,
    results_json
):
    """
    Save a completed similarity analysis associated with a student.
    results_json contains the serialized AI engine output.
    """
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO student_analyses (
            student_id,
            title,
            domain,
            technologies,
            description,
            hybrid_score,
            risk_level,
            results_json
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        student_id,
        title.strip(),
        domain.strip(),
        technologies.strip(),
        description.strip(),
        float(hybrid_score),
        risk_level.strip().upper(),
        results_json
    ))

    analysis_id = cursor.lastrowid
    connection.commit()
    connection.close()

    return analysis_id


def get_student_analyses(student_id):
    """
    Fetch all analysis history for a specific student,
    ordered by date descending.
    """
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, student_id, title, domain, technologies,
               description, hybrid_score, risk_level, created_at
        FROM student_analyses
        WHERE student_id = ?
        ORDER BY created_at DESC, id DESC
    """, (student_id,))

    rows = cursor.fetchall()
    connection.close()

    return [dict(row) for row in rows]


def get_student_analysis_by_id(analysis_id, student_id):
    """
    Fetch a single analysis strictly ensuring it belongs to the given student.
    Prevents any unauthorized access to another student's history.
    """
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM student_analyses
        WHERE id = ? AND student_id = ?
    """, (analysis_id, student_id))

    row = cursor.fetchone()
    connection.close()

    if row:
        return dict(row)
    return None


def get_student_dashboard_stats(student_id):
    """
    Get aggregated statistics for a student's dashboard:
    - Total analyses performed
    - High similarity count
    - Moderate similarity count
    - Low similarity count
    - 5 most recent analyses
    """
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            COUNT(*) AS total,
            SUM(CASE WHEN risk_level = 'HIGH' THEN 1 ELSE 0 END) AS high_count,
            SUM(CASE WHEN risk_level = 'MODERATE' THEN 1 ELSE 0 END) AS moderate_count,
            SUM(CASE WHEN risk_level = 'LOW' THEN 1 ELSE 0 END) AS low_count
        FROM student_analyses
        WHERE student_id = ?
    """, (student_id,))

    stats_row = cursor.fetchone()

    total = stats_row["total"] or 0
    high_count = stats_row["high_count"] or 0
    moderate_count = stats_row["moderate_count"] or 0
    low_count = stats_row["low_count"] or 0

    # Fetch 5 most recent analyses
    cursor.execute("""
        SELECT id, title, domain, technologies, hybrid_score, risk_level, created_at
        FROM student_analyses
        WHERE student_id = ?
        ORDER BY created_at DESC, id DESC
        LIMIT 5
    """, (student_id,))

    recent_rows = cursor.fetchall()

    # Count saved / bookmarked projects
    cursor.execute("""
        SELECT COUNT(*) AS saved_count
        FROM saved_projects
        WHERE student_id = ?
    """, (student_id,))
    saved_row = cursor.fetchone()
    saved_count = saved_row["saved_count"] if saved_row else 0

    connection.close()

    return {
        "total": total,
        "high": high_count,
        "moderate": moderate_count,
        "low": low_count,
        "saved_count": saved_count,
        "recent": [dict(r) for r in recent_rows]
    }


# ==========================================
# SAVED PROJECTS (BOOKMARKS) FUNCTIONS
# ==========================================

def add_bookmark(student_id, project_id):
    """
    Bookmark a project for a student.
    Prevents duplicates using database unique constraint.
    Returns True if added, False if already bookmarked.
    """
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO saved_projects (student_id, project_id)
            VALUES (?, ?)
        """, (int(student_id), int(project_id)))
        connection.commit()
        return True
    except sqlite3.IntegrityError:
        # Either duplicate bookmark or foreign key constraint violation
        return False
    finally:
        connection.close()


def remove_bookmark(student_id, project_id):
    """
    Remove a bookmarked project for a specific student.
    Strictly filters by student_id to prevent modifying other students' bookmarks.
    Returns True if removed, False otherwise.
    """
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM saved_projects
        WHERE student_id = ? AND project_id = ?
    """, (int(student_id), int(project_id)))

    rows_affected = cursor.rowcount
    connection.commit()
    connection.close()

    return rows_affected > 0


def get_saved_projects_by_student(student_id):
    """
    Retrieve all bookmarked projects for a specific student,
    joined with project details from the projects table.
    """
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT p.id, p.title, p.description, p.domain, p.technologies,
               sp.created_at AS saved_at
        FROM saved_projects sp
        JOIN projects p ON sp.project_id = p.id
        WHERE sp.student_id = ?
        ORDER BY sp.created_at DESC, sp.id DESC
    """, (int(student_id),))

    rows = cursor.fetchall()
    connection.close()

    return [dict(row) for row in rows]


def get_student_bookmarked_project_ids(student_id):
    """
    Return a set of project IDs bookmarked by the student.
    Allows fast O(1) membership checks when rendering repository cards.
    """
    if not student_id:
        return set()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT project_id
        FROM saved_projects
        WHERE student_id = ?
    """, (int(student_id),))

    rows = cursor.fetchall()
    connection.close()

    return {row["project_id"] for row in rows}


def is_project_bookmarked(student_id, project_id):
    """
    Check if a specific project is bookmarked by a student.
    """
    if not student_id or not project_id:
        return False

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT 1
        FROM saved_projects
        WHERE student_id = ? AND project_id = ?
        LIMIT 1
    """, (int(student_id), int(project_id)))

    row = cursor.fetchone()
    connection.close()

    return row is not None
