from sqlmodel import create_engine, Session
from fastapi import Depends
from typing import Annotated
from app.core.config import settings


USERNAME = settings.db_username
PASSWORD = settings.db_password
HOST = settings.db_host
PORT = settings.db_port
DB_NAME = settings.db_name

DATABASE_URL = f"mysql+pymysql://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DB_NAME}"

engine = create_engine(DATABASE_URL)

def get_db():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_db)]

