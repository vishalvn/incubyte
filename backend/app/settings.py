from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str = "sqlite:///./salary.db"
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"

settings = Settings()
