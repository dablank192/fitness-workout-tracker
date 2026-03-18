from shlex import join

from certifi import where
from sqlmodel import select, func
from app.db.session import SessionDep
from app.schemas import user_schema, workout_schema
from app.schemas.user_schema import UserRegister
from app.util.helper import hash_password, verify_password
from app.models import user_model, workout_model
from fastapi.security import OAuth2PasswordRequestForm
from fastapi import HTTPException, status
from app.core.security import create_access_token, TOKEN_TIME_EXPIRES_MINUTES
from datetime import timedelta


class User:
    
    def __init__(self, db: SessionDep):
        self.db = db

    def create_user(self, user_data: UserRegister):
        hashed_password = hash_password(user_data.password)

        new_user = user_model.User(**user_data.model_dump())
        new_user.password = hashed_password

        self.db.add(new_user)
        self.db.commit()
        self.db.refresh(new_user)

        return new_user
    
    def login(self, user_data: OAuth2PasswordRequestForm):
        record = select(user_model.User).where(user_model.User.email == user_data.username)
        user_email = self.db.exec(record).first()

        if not user_email:
            raise HTTPException(status_code= status.HTTP_403_FORBIDDEN, detail= "Invalid Credential")

        user_password = verify_password(user_data.password, user_email.password)

        if not user_password:
            raise HTTPException(status_code= status.HTTP_403_FORBIDDEN, detail= "Invalid Credential")
        
        token_expire = timedelta(minutes= TOKEN_TIME_EXPIRES_MINUTES)
        access_token = create_access_token(user_data= {"user_id": user_email.id}, expire_time= token_expire)

        return user_schema.Token(access_token= access_token, token_type= "bearer")


    def change_username(self, user_id: int , user_data: user_schema.UsernameUpdate):
        user = self.db.get(user_model.User, user_id)

        user.sqlmodel_update(user_data)

        return user
    
    
    def workout_report(self, user_id: int):
        #CALCULATE SUM OF EXERCISE VOLUMN
        record = select(func.count(workout_model.WorkoutPlan.id)).where(workout_model.WorkoutPlan.user_id == user_id)

        total_workout = self.db.exec(record).one() or 0

        total_volumn_query = select(
            workout_model.Exercise.name,
            func.sum(workout_model.Workout.set * workout_model.Workout.repetition * workout_model.Workout.weight)
            .label("total_volumn)")
        ).join(
            workout_model.Exercise, workout_model.Workout.exercise_id == workout_model.Exercise.id
        ).join(
            workout_model.WorkoutPlan, workout_model.Workout.workout_plan_id == workout_model.WorkoutPlan.id
        ).where(
            workout_model.WorkoutPlan.user_id == user_id
        ).group_by(
            workout_model.Exercise.name
        )

        total_volumn = self.db.exec(total_volumn_query).all()

        exercise_stat = [workout_schema.VolumnReport(exercise_name= row[0], total_volumn= row[1] or 0) for row in total_volumn]

        return workout_schema.ProgressReport(total_workout= total_workout, exercise_stats= exercise_stat)