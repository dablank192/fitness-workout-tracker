from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel
from pydantic import EmailStr, BaseModel
import uuid


class UsernameUpdate(SQLModel):

    username: str

class UserRegister(SQLModel):
    email: EmailStr
    password: str

class UserOut(SQLModel):

    id: int
    username: str
    created_at: datetime

class TokenData(BaseModel):
    id: Optional[int]

class Token(BaseModel):
    access_token: str
    token_type: str