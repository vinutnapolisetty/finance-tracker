import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()
class Config:
    APP_NAME = os.getenv("APP_NAME")
    DATABASE_URL = os.getenv("DATABASE_URL")
    GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
    JWT_SECRET = os.getenv("JWT_SECRET_KEY")
    ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))
    JWT_ALGORITHM =  os.getenv("JWT_ALGORITHM")
     # Validate required environment variables
    if not JWT_SECRET:
        raise ValueError("JWT_SECRET_KEY is missing in environment variables")
    
    if not JWT_ALGORITHM:
        raise ValueError("JWT_ALGORITHM is missing in environment variables")
    
    if not ACCESS_TOKEN_EXPIRE_MINUTES:
        raise ValueError("ACCESS_TOKEN_EXPIRE_MINUTES is missing in environment variables")

    if not DATABASE_URL:
        raise ValueError("DATABASE_URL is missing in environment variables")

    
config = Config()