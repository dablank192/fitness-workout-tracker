from datetime import datetime
from sqlmodel import SQLModel
from typing import Optional, List


#WE ALREADY HAVE THE EXERCISE DATA, SO WE ONLY NEED THE USER TO INPUT SOME EXERCISE'S ID AND OTHER INFO (SET, REP,...)
class ExerciseOut(SQLModel):
    id: int
    name: str
    description: str
    category: str

class WorkoutCreate(SQLModel):
    exercise_id: int
    set: int
    repetition: int
    weight: int


class WorkoutPlan(SQLModel):
    title: str
    comment: Optional[str] = None
    scheduled_at: Optional[datetime] = None
    exercises: List[WorkoutCreate]

class WorkoutListOut(SQLModel):
    title: str
    comment: Optional[str] = None
    scheduled_at: Optional[datetime] = None
    workout: List[WorkoutCreate]

    model_config = {"from_attributes": True}

#RESPONSE SCHEMA FOR WHEN USER CREATE A WORKOUT PLAN
class WorkoutOut(SQLModel):
    id: int
    user_id: int
    title: str
    comment: str
    scheduled_at: datetime


class WorkoutUpdate(SQLModel):
    title: Optional[str] = None
    comment: Optional[str] = None

class ScheduleUpdate(SQLModel):
    scheduled_at: Optional[datetime] = None


class VolumnReport(SQLModel):
    exercise_name: str
    total_volumn: int

class ProgressReport(SQLModel): #WORKOUT REPORT SCHEMA
    total_workout: int
    exercise_stats: List[VolumnReport]