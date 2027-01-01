from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    openapi_url: str = "/openapi.json"

    # Email notifications. If the key or recipient isn't set, sending is skipped
    mailgun_sending_key: SecretStr | None = None
    mailgun_domain: str = "mg.walkerdauphin.com"
    mailgun_api_base: str = "https://api.mailgun.net"
    notify_to: str | None = None

settings = Settings()
