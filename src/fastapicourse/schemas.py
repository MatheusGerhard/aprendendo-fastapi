from pydantic import BaseModel, EmailStr

class User(BaseModel):
    username : str
    email : EmailStr
    
class RequestUser(User):
    # username
    # email
    # password
    # Usado para vir do request de cadastro
    password : str

class UserDB(RequestUser):
    id : int

class UserDBGet(User):
    id : int


class MultipleUsersGet(BaseModel):
    lista : list[UserDBGet]

class Message(BaseModel):
    message : str

class Token(BaseModel):
    token_type : str
    access_token : str


