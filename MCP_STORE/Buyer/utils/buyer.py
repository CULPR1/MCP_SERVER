from config.init import inv,cart, client, money
from pymongo.errors import PyMongoError

def dict_cart(buyername : str,itemname: str,number : int,unit_price : float,total_price: float,seller_name : str):
    return {
        "buyer_name" : buyername,
        "Item Name" : itemname,
        "Number" : number,
        "cost" : unit_price,
        "Total cost" : total_price,
        "seller name" : seller_name

    }


def choose_seller (itemname : str):
    sellers_list = list(inv.find({"Item name" : itemname.lower()}))
    itemsellers_name = []
    for i in sellers_list:
        itemsellers_name.append(i["seller_name"])
    return itemsellers_name




def addtoCart (buyername : str,itemname : str, itemnumber : int, sellername : str):
    for i in list(inv.find({"Item name" : itemname, "seller_name" : sellername})):   
        if itemnumber <= i["Number"]:
            result = cart.insert_one(dict_cart(buyername,itemname,itemnumber,i["Price"],(i["Price"] * itemnumber),sellername))
            if result.inserted_id:
                return "Item added to cart"
            else:
                return "Item not added to cart"

        elif itemnumber > i["Number"]:
            return "seller does not have that many items in stock"



def listCart(buyername : str):
    items = list(cart.find({"buyer_name" : buyername},{"_id" : 0}))
    return items 




def totalCost(buyername : str):
    b = 0
    for i in cart.find({"buyer_name": buyername}):
        b = b + i["Total cost"]
    return b


def payment(buyername: str, payment_amount: float, totalcost: float):
    try:
        # Remove transaction blocks
        if payment_amount < totalcost:
            raise ValueError("Insufficient funds")

        cart_items = list(cart.find({"buyer_name": buyername}, {"_id": 0}))
        
        if not cart_items:
            raise ValueError("Cart is empty")

        for item in cart_items:
            inv.update_one(
                {"Item name": item["Item Name"], "seller_name": item["seller name"]},
                {"$inc": {"Number": -item["Number"]}}
            )
        
        cart.delete_many({"buyer_name": buyername})
        
        return "Payment completed", cart_items

    except Exception as e:
        return f"Payment failed: {str(e)}", []


# def payment(buyername: str, payment_amount: float, totalcost: float):
#       # Typically initialized elsewhere
#     try:
#         with client.start_session() as session:
#             with session.start_transaction():
#                 # 1. Check sufficient funds (pre-transaction validation)
#                 if payment_amount < totalcost:
#                     raise ValueError("Insufficient funds")

#                 # 2. Get cart items (within transaction)
#                 cart_items = list(cart.find(
#                     {"buyer_name": buyername}, 
#                     {"_id": 0},
#                     session=session  # Added: Ensures consistent read
#                 ))
                
#                 if not cart_items:
#                     raise ValueError("Cart is empty")

#                 # 3. Update inventory (atomic updates)
#                 for item in cart_items:
#                     inv.update_one(
#                         {"Item name": item["Item name"], "seller_name": item["seller name"]},
#                         {"$inc": {"Number": -item["Number"]}},
#                         session=session  # Added: Part of transaction
#                     )
                
#                 # 4. Delete cart items (atomic operation)
#                 cart.delete_many(
#                     {"buyer_name": buyername},
#                     session=session  # Added: Part of transaction
#                 )
                
#                 # Transaction will commit automatically here if no exceptions
#                 return "Payment completed", cart_items

    # except ValueError as e:
    #     # Business logic errors (don't retry these)
    #     return f"Payment failed: {str(e)}", []
    # except PyMongoError as e:
    #     # Database errors (might want to retry)
    #     return f"Payment failed due to database error: {str(e)}", []
    # except Exception as e:
    #     # Catch-all for other exceptions
    #     return f"Unexpected payment error: {str(e)}", []



def clearCart(buyer_name : str, itemname : str | None = None):
    if itemname is None:
        try:
            result = cart.delete_many({"buyer_name": buyer_name})
            return f"Deleted {result.deleted_count} items from cart"
        except Exception as e:
            return f"Delete failed: {str(e)}"
    else:
        try:
            result = cart.delete_one({"buyer_name": buyer_name, "Item Name" : itemname})
            return f"Deleted {result.deleted_count} items from cart"
        except Exception as e:
            return f"Delete failed: {str(e)}"



def searchItem(itemname : str |None = None):
    if itemname is None:
        item_list = list(inv.find({},{"_id" : 0}))
        i = []
        for j in item_list:
            i.append(j)

        return i
    else:
        item_list = list(inv.find({"Item name" : itemname},{"_id" : 0}))
        i = []
        for j in item_list:
            i.append(j)

        return i


def checkBalance(buyername : str):
    for i in money.find({"Buyer_name" : buyername}):
        j = i["balance"]

    return j


def updateBalance(buyername : str, amount_add : float):
    result = money.update_one({"Buyer_name" : buyername},{"$inc": {"balance" : amount_add}})
    if result.matched_count > 0:
        if result.modified_count > 0:
            return "Balance was updated successfully."
        else:
            return "No change to balance."
    else:
        return "No buyer of this user id had a balance account."



def addAccount(buyername: str, amount_add :float | None = None):
    if amount_add is None:
        result = money.insert_one({"Buyer_name" : buyername, "balance" : None})
        return "balance account initialised"
    else :
        result = money.insert_one({"Buyer_name" : buyername, "balance" : amount_add})
        if result.inserted_id :
            return f"balance account added with {str(amount_add)}"
        else:
            return "balance account not initialised"


