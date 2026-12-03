from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/sttl_project"
    CORS_ORIGINS: list[str] = ["http://localhost:5173"]
    MODEL_PATH: str = "app/models/xgb_model.pkl"
    ENCODERS_PATH: str = "app/models/encoders.pkl"

    class Config:
        env_file = ".env"


settings = Settings()
