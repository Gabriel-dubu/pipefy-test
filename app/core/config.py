from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PIPEFY_PIPE_ID: str

    model_config = SettingsConfigDict(
        env_file='.env'
    )
        
settings = Settings()