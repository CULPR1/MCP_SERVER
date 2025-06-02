from utils.buyer import choose_seller, addtoCart, listCart, totalCost, payment, clearCart, searchItem, checkBalance, addAccount, updateBalance
from server import mcp 


@mcp.tool(
    name = "ch_seller",
    description = ''' when the buyer wants to buy an item and the list of items with who the sellers are are displayed,
     this will list all the possible sellers and allow the buyer to choose whose product to add to their cart"

'''
)
def ch_seller(itemname : str):
    return choose_seller(itemname)


@mcp.tool(
    name = "add_Cart",
    description = " when the name of item , seller from whom the product is being chosen and how many units of item required are mentioned, this tool will add the item and details to the buyer's cart"
)
def add_Cart(buyer_name : str, itemname : str, itemnumber : int, sellername : str):
    return addtoCart(buyer_name,itemname,itemnumber,sellername)


@mcp.tool(
    name = "list_cart",
    description = "It lists all the items and units of items in a buyer's cart to allow them to decide if to continue with payment or edit their cart, requires the buyer's name"
)
def list_cart(buyername :  str):
    return listCart(buyername)


@mcp.tool(
    name = "total_cost",
    description = "It gives the total amount that the buyer needs to pay to get all the items in the cart when requested"
)
def total_cost(buyername : str):
    return totalCost(buyername)


@mcp.tool(
    name = "pay_with_account",
    description = "When the buyer with account decides to pay for all the items in his shopping cart, the tool will procedd to use the buyer's name , total cost  and the balance of the buyer's account and complete the transaction, editing stock and so on."
)
def pay_with_account(buyername : str, payment_amount : float, totalcost : float):
    balance_amount = checkBalance(buyername)
    totalC = totalCost(buyername)
    if balance_amount >= totalC:

        res_3, shopping_receipt = payment(buyername, balance_amount, totalC)
        res_9 = updateBalance(buyername,(- totalC))
        return res_3,shopping_receipt,res_9


@mcp.tool(
    name = "pay_without_account",
    description = "When the buyer decides to pay for all the items in his shopping cart, the tool will procedd to use the buyer's name , total cost  and the amount of money the buyer is willing to pay and complete the transaction, editing stock and so on."
)
def pay_without_account(buyername : str, payment_amount : float, totalcost : float):
    return payment(buyername, payment_amount, totalcost)

@mcp.tool(
    name = "clear",
    description = "It allows the buyer to clear his entire inventory or particular item from inventory as need be"
)
def clear(buyer_name : str, itemname : str |None = None):
    return clearCart(buyer_name,itemname)


@mcp.tool(
    name = "search",
    description = "allows the buyer to look for a specific item or browse the shop generally based on the situation"
)
def search(itemname : str | None = None):
    if itemname == None: 
        return searchItem(None)
    else :
        return searchItem(itemname)





@mcp.tool(
    name = "check_balance",
    description = " if buyer has a balance account, this will show the balance amount that the buyer has and can be used to verify if transactions are possible."

)
def check_balance(buyername : str):
    return checkBalance(buyername)



@mcp.tool(
    name = "edit_balance",
    description = "when the buyer wants to add or remove some money from the account, this tool is called, if buyer wants to add the the amount_add should be positive and when removing some amount amount_add is negative"
)
def add_balance(buyername : str, amount_add : float):
    return updateBalance(buyername,amount_add) 
