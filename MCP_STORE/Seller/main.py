# main.py
from server import mcp
from tools.seller_functions import (add_to_inventory, remove_from_inventory, update_item, searchInv)

def main():
    print(" Starting SUPER-STORE servers ...")
    mcp.run()

if __name__ == "__main__":
    main()