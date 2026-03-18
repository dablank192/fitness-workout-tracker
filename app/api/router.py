from fastapi import APIRouter
from app.api.endpoint import user, workout, exercise


api_router = APIRouter()

api_router.include_router(router= user.router)
api_router.include_router(router= workout.router)
api_router.include_router(router= exercise.router)