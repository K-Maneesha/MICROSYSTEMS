
from app.database.db import get_connection


def add_checklist_item(visit_id, item):
    if not item or not item.strip():
        raise ValueError("Checklist item is required.")

    connection = get_connection()

    try:
        count = connection.execute(
            """
            SELECT COUNT(*)
            FROM visit_checklist
            WHERE visit_id = ?
            """,
            (visit_id,)
        ).fetchone()[0]

        if count >= 5:
            raise ValueError("Maximum five checklist items are allowed.")

        cursor = connection.execute(
            """
            INSERT INTO visit_checklist (visit_id, item)
            VALUES (?, ?)
            """,
            (visit_id, item.strip())
        )

        connection.commit()
        return cursor.lastrowid

    finally:
        connection.close()


def get_checklist(visit_id):
    connection = get_connection()

    try:
        return connection.execute(
            """
            SELECT checklist_id, item, is_completed
            FROM visit_checklist
            WHERE visit_id = ?
            ORDER BY checklist_id
            """,
            (visit_id,)
        ).fetchall()

    finally:
        connection.close()


def update_checklist_item(checklist_id, is_completed):
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            UPDATE visit_checklist
            SET is_completed = ?
            WHERE checklist_id = ?
            """,
            (1 if is_completed else 0, checklist_id)
        )

        connection.commit()

        if cursor.rowcount == 0:
            raise ValueError("Checklist item not found.")

        return True

    finally:
        connection.close()


def get_checklist_completion(visit_id):
    items = get_checklist(visit_id)

    total = len(items)
    completed = sum(item[2] for item in items)

    return {
        "total": total,
        "completed": completed,
        "pending": total - completed,
        "completion_percentage": (
            round(completed / total * 100, 2)
            if total else 0
        )
    }
