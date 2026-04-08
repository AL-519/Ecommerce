# core/config.py
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str
    secret_api_key: str

    smtp_host: str
    smtp_port: int
    smtp_user: str
    smtp_password: str

    jwt_secret_key: str
    admin_emails: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24 * 7  # Tokens last 7 days

    # This tells Pydantic to read from the .env file
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


# Instantiate it so it can be imported across your app
settings = Settings()
