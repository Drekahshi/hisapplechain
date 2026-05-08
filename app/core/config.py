from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "HPC Agentic Ecosystem"
    SUPABASE_URL: str = ""
    SUPABASE_KEY: str = ""
    HEDERA_ACCOUNT_ID: str = ""
    HEDERA_PRIVATE_KEY: str = ""

    class Config:
        env_file = ".env"

settings = Settings()
