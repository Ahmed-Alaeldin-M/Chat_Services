from imports import *

Sub_Collection = db.Accounts.Borrowed_Books
Users_Collection = db.Accounts.Users
Books_Collection = db.Accounts.Books

def Sub(User_id,Book_id,Book_Title):
    if Sub_Collection.find_one({"User_id":User_id,"Book_id":Book_id}):
        return {"success":False,"message":"You are already have this book"}
    New = {"User_id":User_id,"Book_id":Book_id,"Book_Title":Book_Title,"time":datetime.now()}
    try:
        result = Sub_Collection.insert_one(New)
        if result:
            return {"success":True,"message":"Have Fun reading"}
        else:
            return {"success":False,"message":"Couldnt complete the Sub"}
    except Exception as e:
        return {"success":False,"message":f"Error : {e}"}
def Sub_tool(userid,bookid):
    """
        This tool allows a user to borrow a book. It automatically handles balance checks, deducts the book price, and records the borrowing transaction. The user and the book will be added to the Borrowed Books Database.

        Args:
            -userid (str): The unique user ID provided by the system.

            -bookid (str): The unique book ID, which can be obtained using the book search tools:

                    Books_search_ByName

                    Books_search_ByCategory

                    Books_search_ByGeneral
    """
    print(f"Sub tool Invoked for user {userid} and book {bookid}")
    if not userid:
        return {"success":False,"message":"Gave it null userID"}
    user_balance = Users_Collection.find_one({"_id":ObjectId(userid)},{"Balance":1,"_id":0})
    book_price = Books_Collection.find_one({"_id":ObjectId(bookid)},{"Price Starting With ($)":1,"Title":1,"_id":0})
    if not user_balance or not book_price:
        return {"success":False,"message":"Not Found the user balance or book price"}
    if user_balance["Balance"] < book_price["Price Starting With ($)"]:
        return {"success":False,"message":"Sorry No engouh balance"}
    result = Sub(userid,bookid,book_price["Title"])
    if result["success"]:
        try:
            Updated = {
                "$set":{
            "Balance":float(user_balance["Balance"]-book_price["Price Starting With ($)"])
            }
            }
            Update_res = Users_Collection.update_one({"_id":ObjectId(userid)},Updated)
            if Update_res.modified_count == 0:
                return {"success": False, "message": f"Error No data found with this User id:{userid}"}
            return {"success": True, "message": f"Updated for with this User id:{userid}"}
        except Exception as e:
            return {"success":False,"message":f"Error : {e}"}
    else:
        return result
    