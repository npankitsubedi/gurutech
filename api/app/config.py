from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Service URLs
    backend_url: str = "http://localhost:8001"
    chatbot_url: str = "http://localhost:8002"

    # CORS
    frontend_origin: str = "http://localhost:3000"

    # SMTP settings
    smtp_host: str = ""
    smtp_port: int = 587
    smtp_username: str = ""
    smtp_password: str = ""
    smtp_from_address: str = ""
    smtp_customer_service_email: str = ""

    class Config:
        env_file = ".env"


settings = Settings()
