from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
import json


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="POSTGRES_", env_file=".env")

    # JSON mapping of logical name -> DSN, e.g.:
    # {"main": "postgresql://user:pass@localhost/mydb"}
    databases: dict[str, str] = {}

    @field_validator("databases", mode="before")
    @classmethod
    def parse_json(cls, v: object) -> object:
        if isinstance(v, str):
            return json.loads(v)
        return v


settings = Settings()
