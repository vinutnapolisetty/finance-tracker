import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()
class Config:
    APP_NAME = os.getenv("APP_NAME", "FinPilot")

    DATABASE_URL = os.getenv("DATABASE_URL")
    GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")

    JWT_SECRET: str = os.getenv("JWT_SECRET") or ""
    JWT_ALGORITHM: str = os.getenv("JWT_ALGORITHM", "HS256")


    ACCESS_TOKEN_EXPIRE_MINUTES = int(
        os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "15")
    )

    # Validate required environment variables
    if not JWT_SECRET:
        raise ValueError(
            "JWT_SECRET_KEY is missing in environment variables"
        )

    if not JWT_ALGORITHM:
        raise ValueError(
            "JWT_ALGORITHM is missing in environment variables"
        )

    if not GOOGLE_CLIENT_ID:
        raise ValueError(
            "GOOGLE_CLIENT_ID is missing in environment variables"
        )

    if not DATABASE_URL:
        raise ValueError(
            "DATABASE_URL is missing in environment variables"
        )

    if ACCESS_TOKEN_EXPIRE_MINUTES <= 0:
        raise ValueError(
            "ACCESS_TOKEN_EXPIRE_MINUTES must be greater than zero"
        )


config = Config()