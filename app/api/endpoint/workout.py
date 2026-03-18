from fastapi import APIRouter, Depends, status, Request
from app.repo import workout_repo
from app.core.security import get_current_user
from app.schemas import workout_schema
from app.models import user_model
from app.core.rate_limit import limiter
from typing import List


router = APIRouter(
    prefix= "/v1",
    tags= ["Workout"]
)


@router.get("/workout/plan", response_model= List[workout_schema.WorkoutListOut])
@limiter.limit("5/minutes")
def list_all_workout(
    request: Request,
    current_user: user_model.User = Depends(get_current_user),
    workout: workout_repo.Workout = Depends()
):
    
    list_workout = workout.list_workout(user_id= current_user.id)

    return list_workout


@router.post("/workout/plan/create", response_model= workout_schema.WorkoutOut)
@limiter.limit("5/minutes")
def create_workout(
    request: Request,
    data: workout_schema.WorkoutPlan,
    current_user: user_model.User = Depends(get_current_user),
    workout: workout_repo.Workout = Depends()
):

    new_workout = workout.create_plan(plan= data, user_id= current_user.id)

    return new_workout


@router.patch("/workout/plan/{id}/update", response_model= workout_schema.WorkoutOut)
@limiter.limit("5/minutes")
def update_workout(
    request: Request,
    id: int,
    data: workout_schema.WorkoutUpdate,
    current_user: user_model.User = Depends(get_current_user),
    workout: workout_repo.Workout = Depends()
):

    update_plan = workout.update_workout(workout_id= id, data= data, user_id= current_user.id)

    return update_plan


@router.patch("/workout/plan/schedule/{id}/update", response_model= workout_schema.WorkoutOut)
@limiter.limit("5/minutes")
def update_schedule(
    request: Request,
    id: int,
    data: workout_schema.ScheduleUpdate,
    current_user: user_model.User = Depends(get_current_user),
    workout: workout_repo.Workout = Depends()
):
    
    update_schedule = workout.update_schedule(workout_id= id, data= data, user_id= current_user.id)

    return update_schedule


@router.delete("/workout/plan/{id}/delete", status_code= status.HTTP_202_ACCEPTED)
@limiter.limit("5/minutes")
def delete_workout(
    request: Request,
    id: int,
    current_user: user_model.User = Depends(get_current_user),
    workout: workout_repo.Workout = Depends()
):
    
    delete_plan = workout.delete_workout(workout_id= id, user_id= current_user.id)

    return delete_plan
