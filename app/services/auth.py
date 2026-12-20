
import hashlib
import hmac

from app.database.db import get_connection


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def create_user(username, password, role, bdm_code=None):
    if role not in ("Admin", "BDM"):
        raise ValueError("Invalid user role")

    if not username or not password:
        raise ValueError("Username and password are required")

    password_hash = hash_password(password)

    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO users (username, password, role, bdm_code)
            VALUES (?, ?, ?, ?)
            """,
            (username, password_hash, role, bdm_code)
        )
        connection.commit()
        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def authenticate_user(username, password):
    connection = get_connection()

    try:
        user = connection.execute(
            """
            SELECT user_id, username, password, role, bdm_code
            FROM users
            WHERE username = ? AND is_active = 1
            """,
            (username,)
        ).fetchone()

        if user is None:
            return None

        entered_hash = hash_password(password)

        if hmac.compare_digest(entered_hash, user[2]):
            return {
                "user_id": user[0],
                "username": user[1],
                "role": user[3],
                "bdm_code": user[4]
            }

        return None

    finally:
        connection.close()
