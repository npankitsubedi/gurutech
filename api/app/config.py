from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Service URLs
    backend_url: str = "http://localhost:8001"
    chatbot_url: str = "http://localhost:8002"

    # CORS
    frontend_origin: str = "http://localhost:3000"
    frontend_origins: str = ""

    # SMTP settings
    smtp_host: str = ""
    smtp_port: int = 587
    smtp_username: str = ""
    smtp_password: str = ""
    smtp_from_address: str = ""
    smtp_customer_service_email: str = ""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def allowed_origins(self) -> list[str]:
        origins = [self.frontend_origin, *self.frontend_origins.split(",")]
        return list(dict.fromkeys(origin.strip() for origin in origins if origin.strip()))


settings = Settings()
