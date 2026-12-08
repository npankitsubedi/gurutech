from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Embedding model
    embedding_model: str = "all-MiniLM-L6-v2"

    # RAG retrieval parameters
    confidence_threshold: float = 0.6
    chunk_size: int = 400  # target tokens
    chunk_overlap: int = 50
    top_k: int = 5
    max_history: int = 10

    # Service configuration
    chatbot_port: int = 8002
    api_gateway_url: str = "http://localhost:8000"
    backend_url: str = "http://localhost:8001"
    admin_reindex_token: str = ""

    # ChromaDB storage
    chroma_persist_directory: str = "storage/chroma"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
