import uuid
from pwdlib import PasswordHash
from datetime import datetime, timezone


password_hash = PasswordHash.recommended()

#GENERATE A RANDOM USERNAME
def generate_username():
    rand = uuid.uuid4().hex[:8]
    user_name = f"user_{rand}"

    return user_name


def hash_password(password):
    return password_hash.hash(password= password)


def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)


def check_time(workout_time: datetime, exception):
    current_time = datetime.now(timezone.utc)

    if workout_time.tzinfo is None: #CHECK IF VALID TIMEZONE
        workout_time = workout_time.replace(tzinfo= timezone.utc)

    if workout_time < current_time:
        raise exception

    return workout_time