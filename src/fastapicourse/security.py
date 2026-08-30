from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone
from jwt import encode, decode, DecodeError
from fastapicourse.settings import settings
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException
from fastapicourse.dbschemas import get_session, UserDatabase
from http import HTTPStatus
from sqlalchemy import select


pwd_context = PasswordHash.recommended()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token") #Checa se a pessoa tem o bearer token, se não tiver, joga pra /token (nosso endpoint de login)

def get_password_hash(senha : str):
    return pwd_context.hash(password=senha)

def verify_password(plain_password : str, hash_password : str):
    return pwd_context.verify(password=plain_password, hash=hash_password)

def create_access_token(data : dict):
    to_encode = data.copy()

    expire = datetime.now(tz=timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({'exp' : expire})

    encoded_jwt = encode(to_encode,settings.SECRET_KEY,algorithm= settings.ALGORITHM)

    return encoded_jwt

async def get_current_user(session = Depends(get_session), token = Depends(oauth2_scheme)):
    credentials_exception =  HTTPException(
        status_code=HTTPStatus.UNAUTHORIZED,
        detail="Could not validate credentials",
        headers=   {'WWW-Authenticate' : 'Bearer'}
    )

    try:
        payload = decode(token, settings.SECRET_KEY, settings.ALGORITHM)    
        subject_email = payload.get('sub')
        if not subject_email:
            raise credentials_exception
    except DecodeError:
        raise credentials_exception

    user = await session.scalar(select(UserDatabase).where(UserDatabase.email == subject_email))

    if not user:
        raise credentials_exception

    return user