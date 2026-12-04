from server import mcp
from utils.user import registerUser, loginUser, logoutUser


@mcp.tool(
    name="register_user",
    description="Creates a new account. Needs a name, a password (6+ characters) and a role, which is 'buyer' or 'seller'. "
                "Buyers get a balance account starting at 0.",
)
def register_user(name: str, password: str, role: str):
    return registerUser(name, password, role)


@mcp.tool(
    name="user_login",
    description="Logs a user in with name and password. Returns their role (buyer or seller) and a session_token. "
                "Every buyer and seller tool needs this session_token; the store works out who the user is from it.",
)
def user_login(name: str, password: str):
    return loginUser(name, password)


@mcp.tool(
    name="user_logout",
    description="Ends the session for the given session_token.",
)
def user_logout(session_token: str):
    return logoutUser(session_token)
