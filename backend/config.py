from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    ANTHROPIC_API_KEY: str = ""
    REDIS_URL: str = "redis://localhost:6379"
    DATABASE_URL: str = "postgresql://sentinelai:sentinelai@localhost:5432/sentinelai"
    
    # ML Model Settings
    ANOMALY_THRESHOLD: float = 0.15
    CONFIDENCE_THRESHOLD: float = 0.7
    
    # Correlation Settings
    TIME_WINDOW_SECONDS: int = 60
    CROSS_LAYER_MULTIPLIER: float = 1.5
    
    # Performance Settings
    MAX_EVENTS_PER_SECOND: int = 500
    BATCH_SIZE: int = 100
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
