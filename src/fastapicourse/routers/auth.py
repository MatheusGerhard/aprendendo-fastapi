from fastapi import APIRouter, HTTPException, Depends
from http import HTTPStatus
from fastapicourse.security import get_session, verify_password, create_access_token, get_current_user
from sqlalchemy import select
from fastapicourse.dbschemas import UserDatabase
from fastapicourse.schemas import Token
from fastapi.security import OAuth2PasswordRequestForm



router = APIRouter(prefix='/auth', tags=['auth'])


@router.post('/token',response_model=Token)
async def login_for_access_token(form_data : OAuth2PasswordRequestForm = Depends(), session = Depends(get_session)):

    user = await session.scalar(select(UserDatabase).where(UserDatabase.email == form_data.username))

    if not user:
        raise HTTPException(
            status_code=HTTPStatus.UNAUTHORIZED,
            detail="Email ou senha incorreto(s)"
        )
    if not verify_password(form_data.password, user.password):
        raise HTTPException(
            status_code=HTTPStatus.UNAUTHORIZED,
            detail="Email ou senha incorreto(s)"
        )

    access_token = create_access_token({'sub' : user.email})

    return {'access_token' : access_token, 'token_type' : 'Bearer'}


@router.post('/refresh', response_model=Token)
def refresh_access_token(user = Depends(get_current_user)):

    new_token = create_access_token(data={'sub' : user.email})

    return {"access_token" : new_token, "token_type" : "Bearer"}