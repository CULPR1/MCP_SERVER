from config.init import inv, normalize


def dict_inv(itemname: str, itemnumber: int, itemprice: float, seller_name: str):
    return {
        "Item name": normalize(itemname),
        "Number": itemnumber,
        "Price": round(itemprice, 2),
        "seller_name": seller_name,
    }


def addItem(itemname: str, itemnumber: int, itemprice: float, seller_name: str):
    # One row per (item, seller): adding stock you already sell tops it up
    # instead of creating a duplicate row.
    result = inv.update_one(
        {"Item name": normalize(itemname), "seller_name": seller_name},
        {"$inc": {"Number": itemnumber}, "$set": {"Price": round(itemprice, 2)}},
        upsert=True,
    )
    if result.upserted_id is not None:
        return f"Added {itemnumber} x {normalize(itemname)} at {round(itemprice, 2)} each."
    return f"Added {itemnumber} more {normalize(itemname)} to existing stock; price set to {round(itemprice, 2)}."


def removeItem(itemname: str, seller_name: str):
    result = inv.delete_one({"Item name": normalize(itemname), "seller_name": seller_name})
    if result.deleted_count == 1:
        return "Item deleted."
    return "You don't have that item in your inventory (nothing was deleted)."


def updateItem(itemname: str, new_number: int, new_price: float, seller_name: str):
    result = inv.update_one(
        {"Item name": normalize(itemname), "seller_name": seller_name},
        {"$set": {"Number": new_number, "Price": round(new_price, 2)}},
    )
    if result.matched_count == 0:
        return "You don't have that item in your inventory."
    if result.modified_count == 0:
        return "Item already had those values (no change needed)."
    return "Item updated."


def searchInventory(seller_name: str, item_name: str | None = None):
    query = {"seller_name": seller_name}
    if item_name:
        query["Item name"] = normalize(item_name)
    return list(inv.find(query, {"_id": 0}))
