from fastapi import APIRouter, Depends
from app.repo import user_repo
from app.schemas import user_schema, workout_schema
from app.models import user_model
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated
from app.core.security import get_current_user


router = APIRouter(
    prefix= "/v1",
    tags= ["User"]
)


@router.post("/user/login", response_model= user_schema.Token)
def login_user(
    data: Annotated[OAuth2PasswordRequestForm, Depends()],
    user: user_repo.User = Depends()
):
    
    user_in = user.login(user_data= data)

    return user_in


@router.post("/user/register", response_model= user_schema.UserOut)
def register_user(
    data: user_schema.UserRegister,
    user: user_repo.User = Depends()
):
    
    create_user = user.create_user(user_data= data)

    return create_user


@router.patch("/user/{id}/username/update", response_model= user_schema.UserOut)
def update_username(
        id: int,
        data: user_schema.UsernameUpdate,
        user: user_repo.User = Depends(),
        current_user: user_model.User = Depends(get_current_user)
):
    
    username_update = user.change_username(user_id= id, user_data= data)

    return username_update


@router.get("/user/report", response_model= workout_schema.ProgressReport)
def get_report(
    user: user_repo.User = Depends(),
    current_user: user_model.User = Depends(get_current_user)
):
    
    report = user.workout_report(user_id= current_user.id)

    return report