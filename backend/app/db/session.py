from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Define the database URL directly to avoid config import issues for now
SQLALCHEMY_DATABASE_URL = "sqlite:///./ts_saloon.db"

# Create the engine
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Create the SessionLocal class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Define the Base class that models will inherit from
Base = declarative_base()