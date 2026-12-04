from pymongo import MongoClient, ASCENDING
from pymongo.errors import PyMongoError

client = MongoClient("mongodb://localhost:27017")
shop = client["SHOP"]
user = shop["User"]
cart = shop["Cart"]
inv = shop["Inventory"]
money = shop["Balance"]
orders = shop["Orders"]


def normalize(name: str) -> str:
    """Item names are stored and searched in one form, so 'Apple ' and 'apple' match."""
    return name.strip().lower()


def _ensure_indexes():
    # Unique indexes stop duplicate users, duplicate stock rows and duplicate
    # balance accounts. If old data already has duplicates, index creation fails;
    # the server still runs, but clean the duplicates up to get the guarantee.
    specs = [
        (user, [("name", ASCENDING)], {"unique": True}),
        (inv, [("Item name", ASCENDING), ("seller_name", ASCENDING)], {"unique": True}),
        (money, [("Buyer_name", ASCENDING)], {"unique": True}),
        (cart, [("buyer_name", ASCENDING)], {}),
        (shop["Sessions"], [("token", ASCENDING)], {"unique": True}),
        (shop["Sessions"], [("expires_at", ASCENDING)], {"expireAfterSeconds": 0}),  # auto-delete expired sessions
    ]
    for coll, keys, opts in specs:
        try:
            coll.create_index(keys, **opts)
        except PyMongoError:
            pass


_ensure_indexes()
