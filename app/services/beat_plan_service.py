
from app.database.db import get_connection


def create_beat_plan(bdm_code, outlet_code, planned_date, sequence_number):
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            INSERT INTO beat_plans (
                bdm_code,
                outlet_code,
                planned_date,
                sequence_number,
                status
            )
            VALUES (?, ?, ?, ?, 'Planned')
            """,
            (bdm_code, outlet_code, planned_date, sequence_number)
        )

        connection.commit()
        return cursor.lastrowid

    finally:
        connection.close()


def get_bdm_beat_plan(bdm_code, planned_date):
    connection = get_connection()

    try:
        return connection.execute(
            """
            SELECT *
            FROM beat_plans
            WHERE bdm_code = ? AND planned_date = ?
            ORDER BY sequence_number
            """,
            (bdm_code, planned_date)
        ).fetchall()

    finally:
        connection.close()


def update_beat_plan_status(plan_id, status):
    allowed_statuses = ["Planned", "Completed", "Skipped"]

    if status not in allowed_statuses:
        raise ValueError("Invalid beat plan status.")

    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            UPDATE beat_plans
            SET status = ?
            WHERE plan_id = ?
            """,
            (status, plan_id)
        )

        connection.commit()

        if cursor.rowcount == 0:
            raise ValueError("Beat plan not found.")

        return True

    finally:
        connection.close()


def delete_beat_plan(plan_id):
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            DELETE FROM beat_plans
            WHERE plan_id = ?
            """,
            (plan_id,)
        )

        connection.commit()

        if cursor.rowcount == 0:
            raise ValueError("Beat plan not found.")

        return True

    finally:
        connection.close()
