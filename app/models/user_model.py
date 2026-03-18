from sqlmodel import Relationship, SQLModel, Field
from pydantic import EmailStr
import uuid
from app.util.helper import generate_username
from typing import List, TYPE_CHECKING
from datetime import datetime

if TYPE_CHECKING:
    from app.models.workout_model import WorkoutPlan


class User(SQLModel, table= True):
    id: int | None = Field(default= None, primary_key= True)
    email: EmailStr | None = Field(default= None)
    username: str = Field(default_factory= generate_username, index= True)
    password: str | None = Field(default= None)
    created_at: datetime | None = Field(default_factory= datetime.now)

    workout_plan: List["WorkoutPlan"] = Relationship(back_populates= "user")
