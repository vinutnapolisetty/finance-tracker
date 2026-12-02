from config import Config
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Create database engine
engine = create_engine(
    url = Config.DATABASE_URL,
    pool_pre_ping=True
)

# Create database session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for all SQLAlchemy models
Base = declarative_base()


# Dependency to provide database sessions to API routes
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
