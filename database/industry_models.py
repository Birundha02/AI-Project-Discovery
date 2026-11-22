from .db import get_connection


def add_industry(
    name,
    description,
    domains,
    opportunities,
    use_cases
):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO industries
        (name, description, domains, opportunities, use_cases)
        VALUES (?, ?, ?, ?, ?)
    """, (
        name,
        description,
        domains,
        opportunities,
        use_cases
    ))

    industry_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return industry_id


def get_all_industries():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM industries
        ORDER BY id
    """)

    industries = cursor.fetchall()

    connection.close()

    return [dict(industry) for industry in industries]   