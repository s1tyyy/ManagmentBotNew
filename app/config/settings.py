from functools import lru_cache
from typing import Annotated

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict


class Settings(BaseSettings):
    bot_token: str = Field(default="", alias="BOT_TOKEN")
    admin_id: int = Field(default=1434127202, alias="ADMIN_ID")
    database_url: str = Field(default="sqlite+aiosqlite:///booking.db", alias="DATABASE_URL")
    time_slots: Annotated[list[str], NoDecode] = Field(
        default_factory=lambda: ["10:00", "11:00", "12:00", "13:00", "14:00", "15:00", "16:00"],
        alias="TIME_SLOTS",
    )
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    @field_validator("time_slots", mode="before")
    @classmethod
    def parse_time_slots(cls, value: str | list[str]) -> list[str]:
        if isinstance(value, list):
            return value
        return [slot.strip() for slot in value.split(",") if slot.strip()]


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
