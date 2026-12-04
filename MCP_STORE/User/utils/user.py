from config.init import user, money
from utils.auth import hash_password, verify_password, create_session, end_session

ROLES = ("buyer", "seller")


def registerUser(name: str, password: str, role: str):
    name, role = name.strip(), role.strip().lower()
    if not name or not password:
        return {"ok": False, "message": "Name and password are required."}
    if role not in ROLES:
        return {"ok": False, "message": "Role must be 'buyer' or 'seller'."}
    if len(password) < 6:
        return {"ok": False, "message": "Password must be at least 6 characters."}
    if user.find_one({"name": name}):
        return {"ok": False, "message": "That name is already registered."}
    user.insert_one({"name": name, "password_hash": hash_password(password), "type": role})
    if role == "buyer":
        money.update_one({"Buyer_name": name}, {"$setOnInsert": {"balance": 0.0}}, upsert=True)
    return {"ok": True, "message": f"Registered {name} as a {role}. Now call user_login."}


def loginUser(name: str, password: str):
    record = user.find_one({"name": name.strip()})
    if record is None:
        return {"ok": False, "message": "Wrong name or password."}

    if "password_hash" in record:
        valid = verify_password(password, record["password_hash"])
    else:
        # Old accounts stored the password in plain text. Check it once, then
        # replace it with a hash so it is never stored in plain text again.
        valid = record.get("password") == password
        if valid:
            user.update_one({"_id": record["_id"]},
                            {"$set": {"password_hash": hash_password(password)}, "$unset": {"password": ""}})

    if not valid:
        return {"ok": False, "message": "Wrong name or password."}  # same message: don't reveal which part was wrong

    token = create_session(record["name"], record["type"])
    return {
        "ok": True,
        "role": record["type"],
        "session_token": token,
        "message": f"Logged in as {record['type']}. Pass session_token to every {record['type']} tool.",
    }


def logoutUser(session_token: str):
    if end_session(session_token):
        return {"ok": True, "message": "Logged out."}
    return {"ok": False, "message": "No active session with that token."}
