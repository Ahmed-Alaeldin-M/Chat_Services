from imports import *
Users_Collection = db.Accounts.Users
Sub_Collection = db.Accounts.Borrowed_Books
def RetriveUserinfo(userid):
    if not ObjectId.is_valid(userid):
        return {"success": False, "message": "ID is not vaild ID","Data":None}
    userInfo = Users_Collection.find_one({"_id":ObjectId(userid)},{"Name":1,"Balance":1,"_id":0})
    userBorrowed_Books = Sub_Collection.find({"User_id":userid},{"Book_Title":1,"_id":0})
    if not userInfo:
        return {"success":False,"message":"Didnt Find user info"}
    if not userBorrowed_Books:
         return {"success":True,"message":"Didint find ant borrowed books","UserInfo":userInfo,"UserborrowedBooks":None}
    return {"success":True,"message":"Everthings works Fine","UserInfo":userInfo,"UserborrowedBooks":list(userBorrowed_Books)}
