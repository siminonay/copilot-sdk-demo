
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=False)
    github_token: str = ""
    model: str = ""
    system_message: str = ""
    timeout_seconds: int = 120
    log_level: str = "ERROR"
    streaming: bool = True
    infinite_sessions_enabled: bool = False

settings = Settings()
