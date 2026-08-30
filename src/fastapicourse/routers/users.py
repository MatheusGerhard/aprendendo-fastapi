from fastapi import APIRouter, HTTPException, Depends
from http import HTTPStatus
from fastapicourse.security import get_session, get_current_user, get_password_hash
from sqlalchemy import select
from fastapicourse.dbschemas import UserDatabase, UserDBGet, AsyncSession   
from fastapicourse.schemas import MultipleUsersGet, RequestUser, User, Message
from typing import Annotated


router = APIRouter(prefix='/users', tags=['users'])

Session = Annotated[AsyncSession, Depends(get_session)]
Current_User = Annotated[UserDatabase, Depends(get_current_user)]

@router.get('/', status_code=HTTPStatus.OK, response_model=MultipleUsersGet)
async def read_users(
                session : Session,
                current_user : Current_User,        
                limit = 10,
                offset = 0
                ):

    users = (await session.scalars(select(UserDatabase).limit(limit).offset(offset))).all()

    if not users:
        raise HTTPException(status_code=HTTPStatus.NOT_FOUND,detail="Página não encontrada")

    return {"lista" : users}

@router.get('/{id}',status_code=HTTPStatus.OK, response_model=UserDBGet)
def read_user(id:int,
                current_user : Current_User
              ):

    if current_user.id !=  id:
        raise HTTPException(
            status_code=HTTPStatus.FORBIDDEN,
            detail="Not enough permissions"
        )

    
    return UserDBGet(username=current_user.username, id= current_user.id, email=current_user.email)

@router.post('/', status_code=HTTPStatus.CREATED,response_model=User)
async def create_user(user : RequestUser, session : Session):

    user_db = UserDatabase(username=user.username, email=user.email,password= get_password_hash(user.password))


    db_procura = await session.scalar(select(UserDatabase).where((UserDatabase.username == user_db.username) | (UserDatabase.email == user_db.email)))
    
    if db_procura:
    
        if db_procura.username == user_db.username:
            raise HTTPException(
                status_code=HTTPStatus.CONFLICT,
                detail="Já existe um usuário com esse nome"
            )
        elif db_procura.email == user_db.email:
            raise HTTPException(
                            status_code=HTTPStatus.CONFLICT,
                            detail="Já existe um usuário com esse email"
                        )
    try:
        session.add(user_db)
        await session.commit()
    except:
        raise HTTPException(status_code=HTTPStatus.INTERNAL_SERVER_ERROR, detail="Erro inesperado do servidors")
    

    return {"username" : user.username, "email" : user.email}


@router.put('/{id}', status_code=HTTPStatus.OK, response_model=User)
async def alter_user(id : int,
                user : User ,
                session : Session,
                current_user : Current_User
                ):

    if current_user.id !=  id:
            raise HTTPException(
                status_code=HTTPStatus.FORBIDDEN,
                detail="Not enough permissions"
            )
    

    verifica_conflito = await session.scalar(select(UserDatabase).where((UserDatabase.username == user.username) | (UserDatabase.email == user.email)))

    if verifica_conflito:
        if verifica_conflito.username == user.username:
                raise HTTPException(
                    status_code=HTTPStatus.CONFLICT,
                    detail="Já existe um usuário com esse nome"
                )
        elif verifica_conflito.email == user.email:
            raise HTTPException(
                    status_code=HTTPStatus.CONFLICT,
                    detail="Já existe um usuário com esse email"
                    )
        

    current_user.username = user.username
    current_user.email = user.email
    
    await session.commit()

    return {"username" : current_user.username, "email" : current_user.email}


@router.delete('/{id}', status_code=HTTPStatus.OK ,response_model=Message)
async def delete_user(id : int,
                session : Session,
                current_user : Current_User
                 ):

    if current_user.id !=  id:
            raise HTTPException(
                status_code=HTTPStatus.FORBIDDEN,
                detail="Not enough permissions"
            )
    

    await session.delete(current_user)
    await session.commit()

    return {"message" : "Usuário deletado com sucesso !!!"}