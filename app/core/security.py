import jwt
from jwt.exceptions import InvalidTokenError
from datetime import datetime, timedelta
from app.schemas.user_schema import TokenData
from fastapi import HTTPException, status, Depends
from fastapi.security import OAuth2PasswordBearer
from app.models.user_model import User
from app.core.config import settings
from typing import Annotated
from app.db.session import SessionDep
from sqlmodel import select


oauth2_scheme = OAuth2PasswordBearer(tokenUrl= "/v1/user/login")

SECRET_KEY = settings.secret_key
ALGORITHMS = settings.algorithms
TOKEN_TIME_EXPIRES_MINUTES = settings.token_time_expires_minutes


def create_access_token(user_data: dict, expire_time: timedelta | None):
    data_encode = user_data.copy()

    if not expire_time:
        expire = datetime.now() + timedelta(minutes= 60)
    
    elif expire_time:
        expire = datetime.now() + expire_time

    data_encode.update({"exp": expire})
    access_token = jwt.encode(data_encode, SECRET_KEY, ALGORITHMS)

    return access_token


def verify_access_token(access_token, credential_exception):
    decoded_token = jwt.decode(access_token, SECRET_KEY, ALGORITHMS)
    user_id = decoded_token.get("user_id")

    try:
        if not user_id:
            raise credential_exception
        
        token_data = TokenData(id= user_id)

    except InvalidTokenError:
        raise credential_exception
    
    return token_data


def get_current_user(access_token: Annotated[str, Depends(oauth2_scheme)], db: SessionDep):
    credential_exception = HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= "User not found", headers= {"WWW-Authenticate": "Bearer"})

    verify_token = verify_access_token(access_token, credential_exception)

    record = select(User).where(User.id == verify_token.id)
    verify_user = db.exec(record).first()

    if not verify_user:
        raise credential_exception
    
    return verify_user
