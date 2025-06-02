from config.init import inv
def dict_inv (itemname : str,itemnumber : int,itemprice : float,seller_name: str):
    return {
        "Item name" :itemname,
        "Number" :itemnumber,
        "Price" :itemprice,
        "seller_name" :seller_name
    }

def addItem(itemname : str,itemnumber : int,itemprice : float,seller_name: str):
    res_1 = inv.insert_one(dict_inv(itemname.lower(),itemnumber,itemprice,seller_name))
    if res_1.inserted_id:
        return "Item added"
    else:
        return "Item was not added"


def removeItem(itemname : str ,seller_name: str ):
    result = inv.delete_one({"Item name":itemname.lower(), "seller_name" :seller_name})
    if result.deleted_count == 1:
        return "Item deleted"
    else:
        return "No item matched the filter criteria (nothing was deleted)"

def updateItem(itemname :str ,new_number : int,new_price : float,seller_name : str):
        old_price = 0.0
        old_number = 0
        k = list(inv.find({"Item name" : itemname.lower(), "seller_name" :seller_name}))
        for i in k:
            old_price = i["Price"]
            old_number = i["Number"]
        result = inv.update_one({"Item name" : itemname.lower(), "seller_name" : seller_name},{"$set":{"Number" : new_number, "Price" : new_price}} )
        if result.matched_count > 0:
            if result.modified_count > 0:
                return "Item was updated successfully."
            else:
                return "Item matched but wasn't modified (no changes needed)."
        else:
            return "No item of that name was in inventory."
    
    #{"item name" : itemname, "old_price" : old_price, "old_number": old_number, "new_number" : new_number , "new_price" : new_price , "seller" : seller_name}

def searchInventory(seller_name : str,item_name : str | None = None):
    if item_name is None:
        items = list(inv.find({"seller_name" : seller_name},{"_id" : 0}))
        return items
    else :
        items = list(inv.find({"Item name" : item_name.lower() ,"seller_name" : seller_name},{"_id" : 0}))
        return items