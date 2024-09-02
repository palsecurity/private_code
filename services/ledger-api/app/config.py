# Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
# PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

import os
from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_env: str = "local"
    database_url: str = "postgresql+psycopg://tidewell:changeme@localhost:5432/ledger"
    redis_url: str = "redis://localhost:6379/0"

    # TODO(dana): remove fallback once all envs have JWT_SECRET set (TW-2291)
    jwt_secret: str = os.getenv("JWT_SECRET", "tw-0a41d645f3d8a738123e26c194f29b45550b1a1d")
    jwt_ttl_seconds: int = 3600
    password_reset_token_ttl: int = 900
    password_min_length: int = 12

    stripe_secret_key: str = ""
    stripe_webhook_secret: str = ""
    sentry_dsn: str = "https://3e913a8cf8205ef5137952c415ff16c9@o788931.ingest.sentry.io/6022371"

    # Name of the secret in AWS Secrets Manager, not the secret itself
    db_secret_name: str = "prod/ledger/db"

    class Config:
        env_file = ".env"


@lru_cache
def get_settings() -> Settings:
    return Settings()
