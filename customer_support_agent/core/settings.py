from __future__ import annotations
from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    app_name: str = "Copilot for Support Agents"
    
    groq_api_key: str = ""
    groq_model: str = "llama3.1-8b-instant"
    llm_temperature: float = 0.2

    openai_api_key: str = ""
    google_api_key: str = ""
    
    workspace_dir: Path = Path(__file__).resolve().parents[2]
    data_dir: Path = Path("data")
    db_path: Path = Path("data/support.db")
    chroma_rag_dir: Path = Path("data/chroma_rag")
    chroma_mem8_dir: Path = Path("data/chroma_mem8")
    knowledge_base_dir: Path = Path("knowledge_base")

    rag_chunk_size: int = 500
    rag_chunk_overlap: int = 120
    rag_top_k: int = 4
    mem8_top_k: int = 3
    
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    
    dashboard_api_url: str = "http://localhost:8000"

    def resolve(self, path: Path) -> Path:
        """Resolve relative paths against the project root."""
        return path if path.is_absolute() else self.workspace_dir / path

    @property
    def db_file(self) -> Path:
        return self.resolve(self.db_path)

    @property
    def chroma_rag_path(self) -> Path:
        return self.resolve(self.chroma_rag_dir)

    @property
    def chroma_mem8_path(self) -> Path:
        return self.resolve(self.chroma_mem8_dir)

    @property
    def knowledge_base_path(self) -> Path:
        return self.resolve(self.knowledge_base_dir)
    
@lru_cache
def get_settings() -> Settings:
    return Settings()


def ensure_directories(config: Settings | None = None) -> None:
    """Create the local directories required by SQLite and ChromaDB."""
    config = config or get_settings()
    
    for path in (
        config.resolve(config.data_dir),
        config.chroma_rag_path,
        config.chroma_mem8_path,
        config.knowledge_base_path,
    ):
        path.mkdir(parents=True, exist_ok=True)