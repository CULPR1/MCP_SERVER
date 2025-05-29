import pymongo
from pymongo import MongoClient
client = MongoClient()
shop = client["SHOP"]
user = shop["User"]
cart = shop["Cart"]
inv = shop["Inventory"]
