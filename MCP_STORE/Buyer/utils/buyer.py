import re
from datetime import datetime, timezone

from config.init import inv, cart, money, orders, normalize


def dict_cart(buyername: str, itemname: str, number: int, unit_price: float, seller_name: str):
    return {
        "buyer_name": buyername,
        "Item Name": itemname,
        "Number": number,
        "cost": unit_price,
        "Total cost": round(unit_price * number, 2),
        "seller name": seller_name,
    }


def choose_seller(itemname: str):
    rows = inv.find({"Item name": normalize(itemname), "Number": {"$gt": 0}}, {"_id": 0})
    return [{"seller": r["seller_name"], "price": r["Price"], "in_stock": r["Number"]} for r in rows]


def addtoCart(buyername: str, itemname: str, itemnumber: int, sellername: str):
    if itemnumber <= 0:
        return "Quantity must be positive."
    item = normalize(itemname)
    stock = inv.find_one({"Item name": item, "seller_name": sellername})
    if stock is None:
        return f"{sellername} does not sell {item}."

    existing = cart.find_one({"buyer_name": buyername, "Item Name": item, "seller name": sellername})
    already = existing["Number"] if existing else 0
    if already + itemnumber > stock["Number"]:
        return f"{sellername} only has {stock['Number']} {item} in stock (you already have {already} in your cart)."

    if existing:  # same item from same seller: increase the quantity instead of adding a second line
        new_number = already + itemnumber
        cart.update_one({"_id": existing["_id"]},
                        {"$set": {"Number": new_number, "Total cost": round(existing["cost"] * new_number, 2)}})
    else:
        cart.insert_one(dict_cart(buyername, item, itemnumber, stock["Price"], sellername))
    return f"Added {itemnumber} {item} from {sellername} to your cart."


def listCart(buyername: str):
    return list(cart.find({"buyer_name": buyername}, {"_id": 0, "buyer_name": 0}))


def totalCost(buyername: str) -> float:
    return round(sum(i["Total cost"] for i in cart.find({"buyer_name": buyername})), 2)


def checkout(buyername: str, use_account: bool, payment_amount: float | None = None):
    """Pay for the whole cart.

    Every step is a single-document atomic update with a condition, and if any
    step fails the earlier steps are undone, so the store never ends up with
    money taken but no stock removed, or stock removed but no payment:
      1. take the money: balance only drops if balance >= total
      2. take the stock: each item only drops if stock >= quantity (no overselling,
         even if two buyers check out the last unit at the same moment)
      3. on any failure, put back the stock already taken and refund the money
    (Full multi-document transactions would need MongoDB running as a replica set.)
    """
    items = list(cart.find({"buyer_name": buyername}))
    if not items:
        return {"ok": False, "message": "Your cart is empty."}
    total = round(sum(i["Total cost"] for i in items), 2)

    if use_account:
        charged = money.update_one({"Buyer_name": buyername, "balance": {"$gte": total}},
                                   {"$inc": {"balance": -total}})
        if charged.modified_count == 0:
            have = checkBalance(buyername)
            if have is None:
                return {"ok": False, "message": "You don't have a balance account."}
            return {"ok": False, "message": f"Not enough balance: total is {total}, you have {have}."}
    else:
        if payment_amount is None or payment_amount < total:
            return {"ok": False, "message": f"Total is {total}; the payment amount must be at least that."}

    taken = []
    for item in items:
        res = inv.update_one(
            {"Item name": item["Item Name"], "seller_name": item["seller name"], "Number": {"$gte": item["Number"]}},
            {"$inc": {"Number": -item["Number"]}},
        )
        if res.modified_count == 0:
            for t in taken:  # undo the stock already taken
                inv.update_one({"Item name": t["Item Name"], "seller_name": t["seller name"]},
                               {"$inc": {"Number": t["Number"]}})
            if use_account:
                money.update_one({"Buyer_name": buyername}, {"$inc": {"balance": total}})  # refund
            return {"ok": False,
                    "message": f"{item['seller name']} no longer has {item['Number']} {item['Item Name']} in stock. "
                               f"Nothing was charged; update your cart and try again."}
        taken.append(item)

    receipt_items = [{k: v for k, v in i.items() if k not in ("_id", "buyer_name")} for i in items]
    order = orders.insert_one({
        "buyer_name": buyername,
        "items": receipt_items,
        "total": total,
        "paid_from": "account" if use_account else "direct",
        "created_at": datetime.now(timezone.utc),
    })
    cart.delete_many({"_id": {"$in": [i["_id"] for i in items]}})  # only the lines we charged for

    result = {"ok": True, "message": "Payment completed.", "order_id": str(order.inserted_id),
              "items": receipt_items, "total": total}
    if use_account:
        result["balance_left"] = checkBalance(buyername)
    else:
        result["change"] = round(payment_amount - total, 2)
    return result


def clearCart(buyer_name: str, itemname: str | None = None):
    query = {"buyer_name": buyer_name}
    if itemname:
        query["Item Name"] = normalize(itemname)
    result = cart.delete_many(query)
    return f"Removed {result.deleted_count} line(s) from your cart."


def searchItem(itemname: str | None = None):
    query = {"Number": {"$gt": 0}}
    if itemname:
        query["Item name"] = {"$regex": re.escape(normalize(itemname))}  # partial match: 'app' finds 'apple'
    return list(inv.find(query, {"_id": 0}))


def checkBalance(buyername: str):
    acct = money.find_one({"Buyer_name": buyername})
    return None if acct is None or acct.get("balance") is None else round(acct["balance"], 2)


def updateBalance(buyername: str, amount_add: float):
    amount_add = round(amount_add, 2)
    if amount_add == 0:
        return "No change to balance."
    query = {"Buyer_name": buyername}
    if amount_add < 0:
        query["balance"] = {"$gte": -amount_add}  # can't withdraw more than you have
    result = money.update_one(query, {"$inc": {"balance": amount_add}})
    if result.modified_count == 1:
        return f"Balance updated. New balance: {checkBalance(buyername)}"
    if checkBalance(buyername) is None:
        return "You don't have a balance account."
    return f"Can't withdraw {-amount_add}: balance is only {checkBalance(buyername)}."
