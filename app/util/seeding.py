from sqlmodel import select, Session
from app.models.workout_model import Exercise
from app.db.session import engine


DATA = [
    {"name": "Push Up", "description": "Push up", "category": "Chest"},
    {"name": "Squat", "description": "Squad", "category": "Legs"},
    {"name": "Pull Up", "description": "Pull up bar", "category": "Back"},
    {"name": "Plank", "description": "Plank", "category": "Core"},
    {"name": "Treadmill Running", "description": "Jogging", "category": "Cardio"}
]

#DATA SEEDING FUNCTION
def data_seeding():
    with Session(engine) as db:

        record = select(Exercise)
        exercise_data = db.exec(record).first()

        if exercise_data:
            print("Table already have data")
            return
        
        data_to_insert = [Exercise(**ex) for ex in DATA]

        db.add_all(data_to_insert)
        
        db.commit()
    
    print("Data seeding successfully")