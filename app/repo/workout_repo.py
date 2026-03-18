from app.db.session import SessionDep
from app.schemas import workout_schema
from app.models import workout_model
from app.util.helper import check_time
from fastapi import HTTPException, status
from sqlmodel import select
from sqlalchemy.orm import selectinload


class Workout:

    def __init__(self, db: SessionDep):
        self.db = db

    def create_plan(self, plan: workout_schema.WorkoutPlan, user_id: int):
        record = plan.model_dump(exclude= {"exercises"})
        exercise_list = plan.exercises

        exception = HTTPException(status_code= status.HTTP_400_BAD_REQUEST, detail= "Invalid schedule time")

        time = check_time(workout_time= plan.scheduled_at, exception= exception)

        db_plan = workout_model.WorkoutPlan(**record)
        db_plan.scheduled_at = time
        db_plan.user_id = user_id

        self.db.add(db_plan)
        self.db.flush()

        for ex in exercise_list:
            db_workout = workout_model.Workout(
                workout_plan_id= db_plan.id,
                exercise_id= ex.exercise_id,
                set= ex.set,
                repetition= ex.repetition,
                weight= ex.weight
            )

            self.db.add(db_workout)

        self.db.commit()
        self.db.refresh(db_plan)

        return db_plan
    

    def update_workout(self, workout_id: int, data: workout_schema.WorkoutUpdate, user_id: int):
        record = self.db.get(workout_model.WorkoutPlan, workout_id)

        if not record:
            raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= "Workout plan not found")
        
        if user_id != record.user_id:
            raise HTTPException(status_code= status.HTTP_403_FORBIDDEN, detail= "Invalid User")
        
        new_plan = data.model_dump(exclude_unset= True)

        record.sqlmodel_update(new_plan)

        return record
    

    def delete_workout(self, workout_id: int, user_id: int):
        record = self.db.get(workout_model.WorkoutPlan, workout_id)

        if not record:
            raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= "Workout plan not found")
        
        if user_id != record.user_id:
            raise HTTPException(status_code= status.HTTP_403_FORBIDDEN, detail= "Invalid User")
        
        self.db.delete(record)
        self.db.commit()

        return {"msg": "Workout plan delete successfully"}
    

    def update_schedule(self, workout_id: int, data: workout_schema.ScheduleUpdate, user_id: int):
        record = self.db.get(workout_model.WorkoutPlan, workout_id)

        if not record:
            raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= "Workout plan not found")
        
        if user_id != record.user_id:
            raise HTTPException(status_code= status.HTTP_403_FORBIDDEN, detail= "Invalid User")

        new_schedule = data.model_dump(exclude_unset= True)
        record.sqlmodel_update(new_schedule)

        return record


    def list_workout(self, user_id: int):
        record = select(workout_model.WorkoutPlan).where(workout_model.WorkoutPlan.user_id == user_id).options(selectinload(workout_model.WorkoutPlan.workout)).order_by(workout_model.WorkoutPlan.scheduled_at)

        all_workout = self.db.exec(record).all()

        return all_workout
    
