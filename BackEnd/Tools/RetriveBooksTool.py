from imports import *
Books_Collection = db.Accounts.Books

def RetriveBooksByName(Name:str):
    Result = Books_Collection.find_one({
        "Title":Name
    })
    if Result:
        return {"success":True,"message":"Yeah we have this Book","Data":Result}
    Result = Books_Collection.find_one({
        "Title":{"$regex":Name,"$options":'i'}
    })
    if Result:
        return {"success":True,"message":f"Maybe you mean {Result["Title"]}","Data":Result}
    return {"success":False,"message":"sorry we dont have this book rn","Data":None}
def RetriveBooksByCatgory(cat):
    Result = Books_Collection.find({
        "Category":{"$regex":cat,"$options":'i'}
    })
    if Result:
        Result = list(Result)
        return {"success":True,"message":f"Maybe you mean {Result[0]["Category"]}","Data":Result}
    return {"success":False,"message":"sorry we dont have this Category rn","Data":None}
def RetriveGenarel(Field: str, Field_value: str):
    """
        This tool searches for books using a specific field name and field value. If one or more matches are found, it returns success = True along with the full details and IDs of the matching books. Otherwise, it returns success = False.

        Available Search Fields (do not use any other):

            -Authors

            -Description

           - Publisher

            -Price Starting With ($)

            -Publish Date (Month)

            -Publish Date (Year)

        Args:

            Field (str): The field to search by. Must be one of the available fields listed above.

            Field_value (str): The value used to search within the selected field, provided by the user.
    """
    print(f"RetriveGenarel Invoked with Field: {Field}, Field_value: {Field_value}")
    Result = Books_Collection.find({
        Field:Field_value
    },{"_id":1,Field:1,"Title":1})
    Result = list(Result)
    if len(Result) != 0:
        return {"success":True,"message":f"Yeah we have this {Field}","Data":Result}
    Result = Books_Collection.find({
        Field:{"$regex":Field_value,"$options":'i'}
    },{"_id":1,Field:1,"Title":1})
    Result = list(Result)
    if len(Result) != 0:
        Result = list(Result)
        return {"success":True,"message":f"Maybe you mean {Result[0][Field]}","Data":Result}
    return {"success":False,"message":f"sorry we dont have this {Field} rn","Data":None}