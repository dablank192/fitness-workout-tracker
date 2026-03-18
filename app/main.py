from fastapi import FastAPI
from app.db.database import create_db_and_table
from app.util.seeding import data_seeding
from app.api.router import api_router
from slowapi import  _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from app.core.rate_limit import limiter


app = FastAPI()

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.include_router(router= api_router)


@app.on_event("startup")
def startup():
    create_db_and_table()
    data_seeding()
