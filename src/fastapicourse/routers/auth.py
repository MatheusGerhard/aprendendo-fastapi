from fastapi import APIRouter, HTTPException, Depends
from http import HTTPStatus
from fastapicourse.security import get_session, verify_password, create_access_token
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