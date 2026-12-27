from app.models.notes import get_connection


def get_all_notes():
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT id, content FROM notes ORDER BY id"
        ).fetchall()

    return [
        {"id": row[0], "content": row[1]}
        for row in rows
    ]

def create_note(content):
    with get_connection() as conn:
        row = conn.execute(
            """
            INSERT INTO notes (content)
            VALUES (%s)
            RETURNING id, content
            """,
            (content,)
        ).fetchone()

    return {
        "id": row[0],
        "content": row[1]
    }

def get_note_by_id(note_id):
    with get_connection() as conn:
        row = conn.execute(
            "SELECT id, content FROM notes WHERE id = %s",
            (note_id,)
        ).fetchone()

    if row is None:
        return None

    return {
        "id": row[0],
        "content": row[1]
    }

def update_note(note_id, content):
    """Update an existing note."""

    with get_connection() as conn:
        row = conn.execute(
            """
            UPDATE notes
            SET content = %s
            WHERE id = %s
            RETURNING id, content
            """,
            (content, note_id)
        ).fetchone()

    if row is None:
        return None

    return {
        "id": row[0],
        "content": row[1]
    }