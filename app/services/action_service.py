
from datetime import datetime

from app.database.db import get_connection


def create_action(visit_id, description, assigned_to=None, due_date=None):
    if not description or not description.strip():
        raise ValueError("Action description is required.")

    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            INSERT INTO visit_actions (
                visit_id,
                action_description,
                assigned_to,
                due_date,
                status
            )
            VALUES (?, ?, ?, ?, 'Pending')
            """,
            (
                visit_id,
                description.strip(),
                assigned_to,
                due_date
            )
        )

        connection.commit()
        return cursor.lastrowid

    finally:
        connection.close()


def get_visit_actions(visit_id):
    connection = get_connection()

    try:
        actions = connection.execute(
            """
            SELECT *
            FROM visit_actions
            WHERE visit_id = ?
            ORDER BY created_at DESC
            """,
            (visit_id,)
        ).fetchall()

        return actions

    finally:
        connection.close()


def update_action_status(action_id, status):
    allowed_statuses = ["Pending", "In Progress", "Completed"]

    if status not in allowed_statuses:
        raise ValueError("Invalid action status.")

    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            UPDATE visit_actions
            SET status = ?
            WHERE action_id = ?
            """,
            (status, action_id)
        )

        connection.commit()

        if cursor.rowcount == 0:
            raise ValueError("Action not found.")

        return True

    finally:
        connection.close()


def delete_action(action_id):
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            DELETE FROM visit_actions
            WHERE action_id = ?
            """,
            (action_id,)
        )

        connection.commit()

        if cursor.rowcount == 0:
            raise ValueError("Action not found.")

        return True

    finally:
        connection.close()
