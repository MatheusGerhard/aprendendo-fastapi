from fastapi import FastAPI, HTTPException
from http import HTTPStatus
from .schemas import UserDB, RequestUser, User, UserDBGet
from .dbschemas import UserDatabase 


app = FastAPI()

database = []

@app.get('/teste/')
def teste():
    user = UserDatabase(email="matheus@gmail.com", password="eueu", username="Fodão") 
    print(f"Id : {user.id}")
    print(f"Nome : {user.username}")
    print(f"Email : {user.email}")
    print(f"Criado em : {user.created_at}")
    return {"Status" : 'pronto'}
    

@app.get('/users/{id}',status_code=HTTPStatus.OK, response_model=UserDBGet)
def red_user(id:int):
    if id<1 or id>len(database):
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail= "Não existe, irmão"
        )
    user = database[id-1]
    return UserDBGet(username=user.username, id= user.id, email=user.email)

@app.post('/users/', status_code=HTTPStatus.CREATED,response_model=User)
def create_user(user : RequestUser):
    user_db = UserDB(**user.model_dump(), id=len(database)+1)
    database.append(user_db)
    return {"username" : user.username, "email" : user.email}


