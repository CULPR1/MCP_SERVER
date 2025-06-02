import pymongo
from pymongo import MongoClient
client = MongoClient("mongodb://localhost:27017")
shop = client["SHOP"]
user = shop["User"]
cart = shop["Cart"]
inv = shop["Inventory"]
money = shop["Balance"]