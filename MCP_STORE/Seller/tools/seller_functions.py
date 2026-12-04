from server import mcp
from utils.auth import require_session
from utils.seller import addItem, removeItem, updateItem, searchInventory


def _seller(session_token: str) -> str:
    return require_session(session_token, "seller")


@mcp.tool(
    name="add_to_inventory",
    description="Adds stock to the logged-in seller's inventory: item name, number of units and price per unit. "
                "If the seller already sells that item, the units are added to the existing stock and the price is updated. "
                "Needs the session_token from user_login.",
)
def add_to_inventory(session_token: str, itemname: str, itemnumber: int, itemprice: float):
    try:
        seller = _seller(session_token)
    except PermissionError as e:
        return f"Error: {e}"
    if not itemname.strip():
        return "Error: Item name cannot be empty"
    if itemnumber <= 0:
        return "Error: Item quantity must be positive"
    if itemprice <= 0:
        return "Error: Item price must be positive"
    try:
        return addItem(itemname, itemnumber, itemprice, seller)
    except Exception as e:
        return f"Database error: {e}"


@mcp.tool(
    name="remove_from_inventory",
    description="Removes an item completely from the logged-in seller's inventory. Needs the session_token and the item name.",
)
def remove_from_inventory(session_token: str, itemname: str):
    try:
        return removeItem(itemname, _seller(session_token))
    except PermissionError as e:
        return f"Error: {e}"


@mcp.tool(
    name="update_item",
    description="Sets a new stock count and price for an item the logged-in seller already sells. "
                "Stock can be 0 (sold out). Needs the session_token.",
)
def update_item(session_token: str, itemname: str, new_number: int, new_price: float):
    try:
        seller = _seller(session_token)
    except PermissionError as e:
        return f"Error: {e}"
    if new_number < 0:
        return "Error: Item quantity cannot be negative"
    if new_price <= 0:
        return "Error: Item price must be positive"
    return updateItem(itemname, new_number, new_price, seller)


@mcp.tool(
    name="searchInv",
    description="Lists the logged-in seller's inventory. With an item name, shows just that item. Needs the session_token.",
)
def searchInv(session_token: str, item_name: str | None = None):
    try:
        return searchInventory(_seller(session_token), item_name)
    except PermissionError as e:
        return f"Error: {e}"
