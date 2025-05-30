from config.init import user
from server import mcp
from utils.user import loginUser

@mcp.tool(
    name = "user_login",
    description = "identifies if a user is registered to the service and identifies if the user is a buyer or seller. It then allows access to tools that are for buyers and sellers"

)
def user_login(name : str, password : str):
    return loginUser(name,password)