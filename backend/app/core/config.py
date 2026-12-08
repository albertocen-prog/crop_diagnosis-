from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/crop_diagnosis"
    jwt_secret: str = "replace-this-secret"
    access_token_minutes: int = 30
    max_upload_bytes: int = 10 * 1024 * 1024
    object_storage_bucket: str = "crop-diagnosis-images"
    model_registry_url: str = ""


def get_settings() -> Settings:
    return Settings()
