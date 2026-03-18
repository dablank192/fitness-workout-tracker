from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    db_username: str
    db_password: str
    db_host: str
    db_port: int
    db_name: str
    secret_key: str
    algorithms: str
    token_time_expires_minutes: int

    class Config:
        env_file = ".env"


settings = Settings()