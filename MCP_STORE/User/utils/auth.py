"""Password hashing and session tokens shared by the User, Buyer and Seller servers.

The three MCP servers run as separate processes, so sessions live in MongoDB
(collection "Sessions") where every server can check them.
"""
import hashlib
import hmac
import secrets
from datetime import datetime, timedelta, timezone

from config.init import shop

sessions = shop["Sessions"]

PBKDF2_ITERATIONS = 200_000
SESSION_HOURS = 12


def hash_password(password: str) -> str:
    """Return 'pbkdf2_sha256$iterations$salt$hash' (never store the plain password)."""
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), PBKDF2_ITERATIONS)
    return f"pbkdf2_sha256${PBKDF2_ITERATIONS}${salt}${digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    try:
        _, iterations, salt, digest = stored.split("$")
    except (ValueError, AttributeError):
        return False
    check = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), int(iterations))
    return hmac.compare_digest(check.hex(), digest)  # constant-time comparison


def create_session(name: str, role: str) -> str:
    token = secrets.token_urlsafe(24)
    sessions.insert_one({
        "token": token,
        "name": name,
        "type": role,
        "expires_at": datetime.now(timezone.utc) + timedelta(hours=SESSION_HOURS),
    })
    return token


def end_session(token: str) -> bool:
    return sessions.delete_one({"token": token}).deleted_count == 1


def require_session(token: str, role: str) -> str:
    """Return the logged-in user's name, or raise PermissionError.

    The user's identity comes from the server-side session, never from a name the
    model passes in, so one user cannot act as another.
    """
    session = sessions.find_one({"token": token})
    if session is None:
        raise PermissionError("Not logged in: call user_login first and pass the session_token it returns.")
    expires = session["expires_at"]
    if expires.tzinfo is None:  # MongoDB returns naive UTC datetimes
        expires = expires.replace(tzinfo=timezone.utc)
    if expires < datetime.now(timezone.utc):
        sessions.delete_one({"token": token})
        raise PermissionError("Session expired: log in again.")
    if session["type"] != role:
        raise PermissionError(f"This tool is for {role}s only; you are logged in as a {session['type']}.")
    return session["name"]
