import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")


@dataclass(frozen=True)
class Settings:
    supabase_url: str
    supabase_anon_key: str
    supabase_service_role_key: str
    tracking_secret: str
    cors_origins: list[str]


settings = Settings(
    supabase_url=os.environ["SUPABASE_URL"].rstrip("/"),
    supabase_anon_key=os.environ["SUPABASE_ANON_KEY"],
    supabase_service_role_key=os.environ["SUPABASE_SERVICE_ROLE_KEY"],
    tracking_secret=os.environ["TRACKING_SECRET"],
    cors_origins=os.environ["CORS_ORIGINS"].split(","),
)
