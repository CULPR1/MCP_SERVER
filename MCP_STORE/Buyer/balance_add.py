"""One-off setup script: give every buyer who has no balance account a starting balance of 10000.
Safe to run more than once (it won't add a second account or reset an existing one)."""
from config.init import user, money

for buyer in user.find({"type": "buyer"}):
    money.update_one({"Buyer_name": buyer["name"]}, {"$setOnInsert": {"balance": 10000.0}}, upsert=True)
print("Balance accounts ready.")
