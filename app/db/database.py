from app.db.session import engine
from sqlmodel import SQLModel


def create_db_and_table():
    SQLModel.metadata.create_all(engine)

    