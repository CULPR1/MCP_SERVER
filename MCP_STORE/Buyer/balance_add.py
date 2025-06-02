from config.init import user,money

for i in user.find({"type" : "buyer"}):
    result = money.insert_one({"Buyer_name" : i["name"],"balance" : 10000.0})
