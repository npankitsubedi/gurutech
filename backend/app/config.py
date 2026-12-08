from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = "sqlite:///./storage/guru_tech.db"
    allowed_image_types: list[str] = ["image/jpeg", "image/png", "image/webp", "image/gif"]
    max_image_size_bytes: int = 10 * 1024 * 1024  # 10 MB

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
