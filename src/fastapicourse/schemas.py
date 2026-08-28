from pydantic import BaseModel, EmailStr

class User(BaseModel):
    username : str
    email : EmailStr
    
class RequestUser(User):
    password : str

class UserDB(RequestUser):
    id : int

class UserDBGet(User):
    id : int
    