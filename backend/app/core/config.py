from pydantic import Field, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", case_sensitive=False)

    environment: str = "development"
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/crop_diagnosis"
    jwt_secret: SecretStr = SecretStr("development-only-change-me")
    access_token_minutes: int = Field(default=15, ge=1, le=60)
    max_upload_bytes: int = Field(default=10 * 1024 * 1024, ge=1024, le=50 * 1024 * 1024)
    object_storage_bucket: str = "crop-diagnosis-images"
    model_registry_url: str = ""
    cors_origins: list[str] = Field(default_factory=list)
    otel_exporter_otlp_endpoint: str = ""

    @model_validator(mode="after")
    def enforce_production_secrets(self):
        if self.environment.lower() == "production":
            secret = self.jwt_secret.get_secret_value()
            if secret == "development-only-change-me" or len(secret) < 32:
                raise ValueError("JWT_SECRET must be set to at least 32 characters in production")
            if not self.database_url.startswith("postgresql+asyncpg://"):
                raise ValueError("Production DATABASE_URL must use PostgreSQL with asyncpg")
            if not self.cors_origins:
                raise ValueError("CORS_ORIGINS must explicitly list trusted production origins")
        return self


def get_settings() -> Settings:
    return Settings()
