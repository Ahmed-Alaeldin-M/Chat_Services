from imports import *
db = MongoClient(host=os.environ.get("MongoDB"))
Users_Col = db.Accounts.Users
def CreateUser(Name,Email,Password,Balance):
    New = {
        "Name":Name,
        "Email":Email,
        "Password":Password,
        "Balance":Balance
    }
    try:
        ID = Users_Col.insert_one(New)
        return {"success":True,"ID":str(ID.inserted_id),"Message":"Worked Fine"}
    except Exception as e:
        return {"success":False,"ID":None,"Message":f"Error: {e}"}
def FindUser(Email,password):
    result = Users_Col.find_one({
        "Email":Email,
        "Password":password
    })
    if result:
        return {"success":True,"ID":str(result["_id"]),"Message":"Worked Fine"}
    else:
        return {"success":False,"ID":None,"Message":f"No User Found"}
        