from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "DocQuery"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    UPLOAD_DIR: str = "data/uploads"
    CHROMA_DB_DIR: str = "data/chroma_db"

    GEMINI_API_KEY: str = ""
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()