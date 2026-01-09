from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "NEXUS AI API"
    DATABASE_URL: str = "postgresql://nexus_user:nexus_password@db:5432/nexus_db"
    
    class Config:
        env_file = ".env"

settings = Settings()
