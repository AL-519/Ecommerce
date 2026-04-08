# core/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from core.config import settings

# Create the SQLAlchemy engine connecting to PostgreSQL
engine = create_engine(settings.database_url)

# Create a session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for our database models to inherit from
Base = declarative_base()

# The real Dependency that yields a database session and closes it safely


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
