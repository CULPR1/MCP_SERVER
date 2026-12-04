from server import mcp
from utils.auth import require_session
from utils.buyer import (choose_seller, addtoCart, listCart, totalCost, checkout,
                         clearCart, searchItem, checkBalance, updateBalance)


def _buyer(session_token: str) -> str:
    return require_session(session_token, "buyer")


# --- Browsing: no login needed -------------------------------------------------

@mcp.tool(
    name="search",
    description="Browses the shop. With no item name it lists everything in stock; with an item name "
                "(partial names work) it lists matching items with seller, price and stock.",
)
def search(itemname: str | None = None):
    return searchItem(itemname)


@mcp.tool(
    name="ch_seller",
    description="For one item, lists every seller who has it in stock with their price and stock, "
                "so the buyer can choose whose product to add to the cart.",
)
def ch_seller(itemname: str):
    return choose_seller(itemname)


# --- Cart and payment: need the session_token from user_login ------------------

@mcp.tool(
    name="add_Cart",
    description="Adds units of an item from a chosen seller to the logged-in buyer's cart. "
                "Fails if the seller doesn't have enough stock. Needs the session_token.",
)
def add_Cart(session_token: str, itemname: str, itemnumber: int, sellername: str):
    try:
        return addtoCart(_buyer(session_token), itemname, itemnumber, sellername)
    except PermissionError as e:
        return f"Error: {e}"


@mcp.tool(
    name="list_cart",
    description="Lists the items, quantities and prices in the logged-in buyer's cart. Needs the session_token.",
)
def list_cart(session_token: str):
    try:
        return listCart(_buyer(session_token))
    except PermissionError as e:
        return f"Error: {e}"


@mcp.tool(
    name="total_cost",
    description="Returns the total the logged-in buyer would pay for everything in the cart. Needs the session_token.",
)
def total_cost(session_token: str):
    try:
        return totalCost(_buyer(session_token))
    except PermissionError as e:
        return f"Error: {e}"


@mcp.tool(
    name="pay_with_account",
    description="Pays for the whole cart from the logged-in buyer's balance account. The store works out the total itself. "
                "Either everything goes through (money and stock taken, receipt returned) or nothing is charged. "
                "Needs the session_token.",
)
def pay_with_account(session_token: str):
    try:
        return checkout(_buyer(session_token), use_account=True)
    except PermissionError as e:
        return f"Error: {e}"


@mcp.tool(
    name="pay_without_account",
    description="Pays for the whole cart with a direct payment. payment_amount must be at least the cart total; "
                "change is returned. Either everything goes through or nothing does. Needs the session_token.",
)
def pay_without_account(session_token: str, payment_amount: float):
    try:
        return checkout(_buyer(session_token), use_account=False, payment_amount=payment_amount)
    except PermissionError as e:
        return f"Error: {e}"


@mcp.tool(
    name="clear",
    description="Empties the logged-in buyer's cart, or removes just one item if an item name is given. Needs the session_token.",
)
def clear(session_token: str, itemname: str | None = None):
    try:
        return clearCart(_buyer(session_token), itemname)
    except PermissionError as e:
        return f"Error: {e}"


@mcp.tool(
    name="check_balance",
    description="Shows the logged-in buyer's account balance. Needs the session_token.",
)
def check_balance(session_token: str):
    try:
        bal = checkBalance(_buyer(session_token))
    except PermissionError as e:
        return f"Error: {e}"
    return "You don't have a balance account." if bal is None else bal


@mcp.tool(
    name="edit_balance",
    description="Adds money to (positive amount_add) or withdraws money from (negative amount_add) the logged-in "
                "buyer's balance account. Can't withdraw more than the balance. Needs the session_token.",
)
def add_balance(session_token: str, amount_add: float):
    try:
        return updateBalance(_buyer(session_token), amount_add)
    except PermissionError as e:
        return f"Error: {e}"
