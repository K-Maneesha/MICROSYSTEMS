
from datetime import datetime

from app.database.db import get_connection


def create_visit(bdm_code, outlet_code, visit_date):
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            INSERT INTO visits (
                bdm_code, outlet_code, visit_date, status
            )
            VALUES (?, ?, ?, 'Planned')
            """,
            (bdm_code, outlet_code, visit_date)
        )

        connection.commit()
        return cursor.lastrowid

    finally:
        connection.close()


def check_in(visit_id, gps_verified, gps_accuracy, gps_distance):
    if not gps_verified:
        raise ValueError("GPS verification is required before check-in.")

    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            UPDATE visits
            SET check_in = ?,
                gps_verified = ?,
                gps_accuracy = ?,
                gps_distance = ?,
                status = 'In Progress'
            WHERE visit_id = ? AND status = 'Planned'
            """,
            (
                datetime.now().isoformat(timespec="seconds"),
                1,
                gps_accuracy,
                gps_distance,
                visit_id
            )
        )

        connection.commit()

        if cursor.rowcount == 0:
            raise ValueError("Visit not found or not in Planned status.")

    finally:
        connection.close()


def check_out(visit_id):
    connection = get_connection()

    try:
        visit = connection.execute(
            """
            SELECT check_in, status
            FROM visits
            WHERE visit_id = ?
            """,
            (visit_id,)
        ).fetchone()

        if visit is None or visit[1] != "In Progress" or not visit[0]:
            raise ValueError("Visit is not currently in progress.")

        check_out_time = datetime.now()

        check_in_time = datetime.fromisoformat(visit[0])
        duration = int(
            (check_out_time - check_in_time).total_seconds() / 60
        )

        connection.execute(
            """
            UPDATE visits
            SET check_out = ?,
                duration_minutes = ?,
                status = 'Completed'
            WHERE visit_id = ?
            """,
            (
                check_out_time.isoformat(timespec="seconds"),
                duration,
                visit_id
            )
        )

        connection.commit()

    finally:
        connection.close()


def get_visit_by_id(visit_id):
    connection = get_connection()

    try:
        visit = connection.execute(
            "SELECT * FROM visits WHERE visit_id = ?",
            (visit_id,)
        ).fetchone()

        return visit

    finally:
        connection.close()


def get_bdm_visits(bdm_code):
    connection = get_connection()

    try:
        visits = connection.execute(
            """
            SELECT *
            FROM visits
            WHERE bdm_code = ?
            ORDER BY visit_date DESC
            """,
            (bdm_code,)
        ).fetchall()

        return visits

    finally:
        connection.close()
