from pydantic import BaseSettings, Field, AnyHttpUrl
from typing import List


class Settings(BaseSettings):
    MONGO_URI: str = Field("mongodb://mongodb:27017", env="MONGO_URI")
    MONGO_DB: str = Field("notebook_app", env="MONGO_DB")
    SECRET_KEY: str = Field("changeme", env="SECRET_KEY")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(30, env="ACCESS_TOKEN_EXPIRE_MINUTES")
    REFRESH_TOKEN_EXPIRE_DAYS: int = Field(7, env="REFRESH_TOKEN_EXPIRE_DAYS")
    CORS_ORIGINS: List[AnyHttpUrl] = Field(["http://localhost:3000"], env="CORS_ORIGINS")

    class Config:
        env_file = "../.env"


settings = Settings()
