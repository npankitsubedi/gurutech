from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    frontend_origin: str = "http://localhost:3000"
    backend_url: str = "http://localhost:8001"
    chatbot_url: str = "http://localhost:8002"
    email_api_key: str = ""
    email_api_url: str = "https://api.resend.com/emails"
    email_from: str = "noreply@gurutechnology.com.np"
    contact_email_to: str = "info@gurutechnology.com.np"

    class Config:
        env_file = ".env"


settings = Settings()
