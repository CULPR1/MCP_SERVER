from config.init import user,inv,cart
from server import mcp
from utils.interaction import listShop
from utils.seller import dict_inv, addItem , removeItem , updateItem , searchInventory


@mcp.tool()
def list_(value: bool):
    """
    Lists all the items in the database when requested
    Required values are whether the person wants the list or not, like if true value = True and if false value = False
    """
    return listShop(value)

@mcp.tool(
    name = "add_to_inventory",
    description = "Adds a particular item to the seller's database with details such as item name, number of units, price of each unit and seller's name",
    # parameters = {
    #     "type" : "object",
    #     "properties" : {
    #         "itemname" : {
    #             "type" : "string",
    #             "description" : "Name of item being added to inventory"
    #         },
    #         "itemnumber" : {
    #             "type" : "integer",
    #             "description" : "Number of units of item being added to inventory"
    #         },
    #         "itemprice":{
    #             "type" : "number",
    #             "description" : "price of each unit"
    #         },
    #         "seller_name":{
    #             "type" : "string",
    #             "description" : "The name of the seller whose inventory is being accessed "
    #         }
    #     }
    # },
    #required = ["itemname","itemnumber","itemprice","seller_name"]

)
def add_to_inventory(itemname : str , itemnumber : int, itemprice : float, seller_name: str):
    if itemnumber <= 0:
        return "Error: Item quantity must be positive"             #Error validation
    if itemprice <= 0:
        return "Error: Item price must be positive"
    if not seller_name.strip():
        return "Error: Seller name cannot be empty"
    
    try :
        return addItem(itemname,itemnumber,itemprice,seller_name)
    except Exception as e:
        return f"Database error : {str(e)}"




@mcp.tool(
    name = "remove_from_inventory",
    description = "Removes a particular item from the seller's database with details such as item name and seller's name",
    # parameters = {
    #     "type" : "object",
    #     "properties" : {
    #         "itemname" : {
    #             "type" : "string",
    #             "description" : "Name of item being removed from inventory"
    #         },
    #         "seller_name":{
    #             "type" : "string",
    #             "description" : "The name of the seller whose inventory is being accessed "
    #         }
    #     }
    # },
    # required = ["itemname","seller_name"]

)
def remove_from_inventory(itemname : str, seller_name: str):
    return removeItem(itemname,seller_name)



@mcp.tool(
     name = "update_item",
    description = "Updates a particular item in the seller's database with new details such as new number of units and new price of each unit",
    # parameters = {
    #     "type" : "object",
    #     "properties" : {
    #         "itemname" : {
    #             "type" : "string",
    #             "description" : "Name of item being added to inventory"
    #         },
    #         "new_number" : {
    #             "type" : "integer",
    #             "description" : "the new number of units of item to be edited into inventory"
    #         },
    #         "new_price":{
    #             "type" : "number",
    #             "description" : "new price of each unit to be edited"
    #         },
    #         "seller_name":{
    #             "type" : "string",
    #             "description" : "The name of the seller whose inventory is being accessed "
    #         }
    #     }
    # },
    # required = ["itemname","new_number","new_price","seller_name"]

)
def update_item(itemname : str, new_number : int, new_price : float, seller_name: str):
    if new_number <= 0:
        return "Error: Item quantity must be positive"             #Error validation
    if new_price <= 0:
        return "Error: Item price must be positive"
    if not seller_name.strip():
        return "Error: Seller name cannot be empty"
    if searchInventory(seller_name,itemname) == []:
        return "Seller does not have that item in inventory"
    else:
        return updateItem(itemname,new_number,new_price,seller_name)


@mcp.tool(
    name = "searchInv",
    description = "searchs for a particulat item in the seller's inventory, The query can be made to be general or specific. With just the seller's name it will list all the items in the seller's inventory, with item name also given, it will give details of specific item in inventory ",
    # parameters = {
    #     "type" : "object",
    #     "properties" : {
    #         "itemname" : {
    #             "type" : "string",
    #             "description" : "Name of item being removed from inventory(optional)"
    #         },
    #         "seller_name":{
    #             "type" : "string",
    #             "description" : "The name of the seller whose inventory is being accessed "
    #         }
    #     }
    # },
    # required = ["seller_name"]

)
def searchInv(seller_name : str,item_name = None):
    return searchInventory(seller_name,item_name)


# @mcp.tool(
#     name = "add_item_to_inventory"
#     description = "Adds a particular item to the seller's database with details such as item name, number of units, price of each unit and seller's name]"
#     parameters = {
#         "type" : "object"
#         "properties" : {
#             "itemname" : {
#                 "type" : "string"
#                 "description" : "Name of item being added to inventory"
#             },
#             "itemnumber" : {
#                 "type" : "integer"
#                 "description" : "Number of units of item being added to inventory"
#             },
#             "itemprice":{
#                 "type" : "float"
#                 "description" : "price of each unit"
#             },
#             "seller_name":{
#                 "type" : "string"
#                 "description" : "The name of the seller whose inventory is being accessed "
#             }
#         }
#     }
#     required = [itemname,itemnumber,itemprice,sellername]

# )