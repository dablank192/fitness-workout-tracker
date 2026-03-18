from fastapi import APIRouter, Depends
from app.repo.exercise_repo import Exercise
from app.models import workout_model
from app.core.security import get_current_user
from app.schemas import workout_schema
from typing import List


router = APIRouter(
    prefix= "/v1",
    tags= ["Exercise"]
)


@router.get("/exercise/list", response_model= List[workout_schema.ExerciseOut])
def list_exercise(
    ex: Exercise = Depends(),
    current_user: workout_model.Exercise = Depends(get_current_user)
):
    
    list_all = ex.list_all_exercise()

    return list_all


@router.get("/exercise/{id}", response_model= workout_schema.ExerciseOut)
def get_exercise(
    id: int,
    ex: Exercise = Depends(),
    current_user: workout_model.Exercise = Depends(get_current_user)
):
    
    exercise = ex.get_exercise(id= id)

    return exercise