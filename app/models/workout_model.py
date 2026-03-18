from sqlmodel import SQLModel, Field, Relationship, JSON, Column
from datetime import datetime
from typing import Optional, List, Any, TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.user_model import User


class Exercise(SQLModel, table= True):

    id: int | None = Field(default= None, primary_key= True)
    name: str | None = Field(default= None, index= True)
    description: str | None = Field(default= None)
    category: str | None = Field(default= None)

    workout: List["Workout"] = Relationship(back_populates= "exercise")


class WorkoutPlan(SQLModel, table= True):

    id: int | None = Field(default= None, primary_key= True)
    user_id: int | None = Field(default= None, index= True, foreign_key= "user.id")
    title: str | None = Field(default= None)
    comment: Optional[str] | None = Field(default= None)
    scheduled_at: Optional[datetime] | None = Field(default= None)

    workout: List["Workout"] = Relationship(back_populates= "workout_plan")
    user: Optional["User"] = Relationship(back_populates= "workout_plan")


class Workout(SQLModel, table= True):

    id: int | None = Field(default= None, primary_key= True)
    workout_plan_id: int | None = Field(default= None, index= True, foreign_key= "workoutplan.id")
    exercise_id: int | None = Field(default= None, index= True, foreign_key= "exercise.id")
    set: int | None = Field(default= None)
    repetition: int | None = Field(default= None)
    weight: int | None = Field(default= None)

    exercise: Optional["Exercise"] = Relationship(back_populates="workout")
    workout_plan: Optional["WorkoutPlan"] = Relationship(back_populates= "workout")