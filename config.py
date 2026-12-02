import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()
class Config:
    APP_NAME = os.getenv("APP_NAME")
    DATABASE_URL = os.getenv("DATABASE_URL","")
    GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
    JWT_SECRET = os.getenv("JWT_SECRET_KEY")
    ACCESS_TOKEN_EXPIRE_MINUTES = os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")
    JWT_ALGORITHM =  os.getenv("JWT_ALGORITHM")
    
config = Config()