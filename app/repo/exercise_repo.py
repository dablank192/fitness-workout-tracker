from app.db.session import SessionDep
from app.models import workout_model
from sqlmodel import select
from fastapi import HTTPException, status


class Exercise:

    def __init__(self, db: SessionDep):
        self.db = db

    def list_all_exercise(self):
        record = select(workout_model.Exercise)

        all_exercise = self.db.exec(record).all()

        return all_exercise
    
    def get_exercise(self, id: int):
        exercise = self.db.get(workout_model.Exercise, id)

        if not exercise:
            raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= "Exercise not found")
        
        return exercise
    
    