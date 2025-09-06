from imports import *
class User(BaseModel):
    Name:str
    Email:EmailStr
    Password:str
    Balance:int
class BookSearchInput(BaseModel):
    Field: str
    Field_value: str
        