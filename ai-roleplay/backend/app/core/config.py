"""
Конфигурация приложения
"""
from pydantic_settings import BaseSettings
from pydantic import Field
from typing import List, Optional
from functools import lru_cache


class Settings(BaseSettings):
    """Настройки приложения"""
    
    # Application
    APP_NAME: str = Field(default="AI Roleplay Platform", description="Название приложения")
    APP_VERSION: str = Field(default="1.0.0", description="Версия приложения")
    DEBUG: bool = Field(default=False, description="Режим отладки")
    ENVIRONMENT: str = Field(default="development", description="Окружение")
    
    # Server
    HOST: str = Field(default="0.0.0.0", description="Хост сервера")
    PORT: int = Field(default=8000, description="Порт сервера")
    
    # Database
    DATABASE_URL: str = Field(
        default="postgresql+asyncpg://postgres:postgres@localhost:5432/ai_roleplay",
        description="URL подключения к базе данных"
    )
    DATABASE_POOL_SIZE: int = Field(default=20, description="Размер пула соединений БД")
    DATABASE_MAX_OVERFLOW: int = Field(default=10, description="Максимальное количество переполнений пула")
    
    # Redis
    REDIS_URL: str = Field(default="redis://localhost:6379/0", description="URL подключения к Redis")
    REDIS_PASSWORD: Optional[str] = Field(default=None, description="Пароль Redis")
    
    # Qdrant Vector DB
    QDRANT_URL: str = Field(default="http://localhost:6333", description="URL подключения к Qdrant")
    QDRANT_API_KEY: Optional[str] = Field(default=None, description="API ключ Qdrant")
    QDRANT_COLLECTION_NAME: str = Field(default="character_memories", description="Коллекция Qdrant")
    
    # Security
    SECRET_KEY: str = Field(description="Секретный ключ для JWT")
    ALGORITHM: str = Field(default="HS256", description="Алгоритм шифрования JWT")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=30, description="Время жизни access токена")
    REFRESH_TOKEN_EXPIRE_DAYS: int = Field(default=7, description="Время жизни refresh токена")
    
    # CORS
    CORS_ORIGINS: List[str] = Field(
        default=["http://localhost:3000", "http://localhost:3001"],
        description="Разрешённые CORS.origin"
    )
    
    # Rate Limiting
    RATE_LIMIT_PER_SECOND: int = Field(default=10, description="Лимит запросов в секунду")
    RATE_LIMIT_PER_MINUTE: int = Field(default=100, description="Лимит запросов в минуту")
    
    # AI Providers
    OPENAI_API_KEY: Optional[str] = Field(default=None, description="API ключ OpenAI")
    ANTHROPIC_API_KEY: Optional[str] = Field(default=None, description="API ключ Anthropic")
    GOOGLE_API_KEY: Optional[str] = Field(default=None, description="API ключ Google")
    DEEPSEEK_API_KEY: Optional[str] = Field(default=None, description="API ключ DeepSeek")
    OPENROUTER_API_KEY: Optional[str] = Field(default=None, description="API ключ OpenRouter")
    GROQ_API_KEY: Optional[str] = Field(default=None, description="API ключ Groq")
    MISTRAL_API_KEY: Optional[str] = Field(default=None, description="API ключ Mistral")
    TOGETHER_API_KEY: Optional[str] = Field(default=None, description="API ключ Together AI")
    FIREWORKS_API_KEY: Optional[str] = Field(default=None, description="API ключ Fireworks")
    COHERE_API_KEY: Optional[str] = Field(default=None, description="API ключ Cohere")
    XAI_API_KEY: Optional[str] = Field(default=None, description="API ключ xAI")
    
    # Local Models
    OLLAMA_BASE_URL: str = Field(default="http://localhost:11434", description="URL Ollama")
    LM_STUDIO_BASE_URL: str = Field(default="http://localhost:1234", description="URL LM Studio")
    VLLM_BASE_URL: str = Field(default="http://localhost:8001", description="URL vLLM")
    
    # Storage
    STORAGE_TYPE: str = Field(default="local", description="Тип хранилища (local/s3)")
    STORAGE_PATH: str = Field(default="./storage", description="Путь к локальному хранилищу")
    S3_BUCKET: Optional[str] = Field(default=None, description="S3 бакет")
    S3_ACCESS_KEY: Optional[str] = Field(default=None, description="S3 Access Key")
    S3_SECRET_KEY: Optional[str] = Field(default=None, description="S3 Secret Key")
    S3_REGION: str = Field(default="us-east-1", description="S3 регион")
    
    # Celery
    CELERY_BROKER_URL: str = Field(default="redis://localhost:6379/1", description="URL брокера Celery")
    CELERY_RESULT_BACKEND: str = Field(default="redis://localhost:6379/2", description="URL бэкенда результатов Celery")
    
    # Logging
    LOG_LEVEL: str = Field(default="INFO", description="Уровень логирования")
    LOG_FORMAT: str = Field(default="json", description="Формат логов")
    
    # Monitoring
    PROMETHEUS_ENABLED: bool = Field(default=True, description="Включить Prometheus")
    SENTRY_DSN: Optional[str] = Field(default=None, description="Sentry DSN")
    
    # Email
    SMTP_HOST: str = Field(default="smtp.gmail.com", description="SMTP хост")
    SMTP_PORT: int = Field(default=587, description="SMTP порт")
    SMTP_USER: Optional[str] = Field(default=None, description="SMTP пользователь")
    SMTP_PASSWORD: Optional[str] = Field(default=None, description="SMTP пароль")
    SMTP_FROM_EMAIL: str = Field(default="noreply@airoleplay.com", description="Email отправителя")
    
    # Features
    ENABLE_NSFW: bool = Field(default=False, description="Включить NSFW контент")
    MAX_CONTEXT_SIZE: int = Field(default=128000, description="Максимальный размер контекста")
    MAX_MEMORY_ITEMS: int = Field(default=1000, description="Максимальное количество элементов памяти")
    EMBEDDING_MODEL: str = Field(
        default="sentence-transformers/all-MiniLM-L6-v2",
        description="Модель для эмбеддингов"
    )
    
    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """Получить настройки приложения"""
    return Settings()


settings = get_settings()
