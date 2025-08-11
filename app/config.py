
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str
    JWT_SECRET: str
    JWT_ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    # Tell Pydantic to load from `.env` file
    model_config = SettingsConfigDict(env_file=".env")

# Create settings instance
settings = Settings()
