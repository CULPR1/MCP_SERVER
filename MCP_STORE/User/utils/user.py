from config.init import user

def loginUser(name : str, password : str):
    user_ls = list(user.find({"name" : name,"password" : password},{"_id" : 0}))
    if len(user_ls) == 0 :
        return "No user of the name and password"
    else:
        return user_ls[0]["type"]
