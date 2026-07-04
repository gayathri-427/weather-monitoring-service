"""
Database connection setup using SQLAlchemy.
Works with SQLite out of the box; switch DATABASE_URL to Postgres in .env
if you prefer Postgres (no other code change needed).
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from app.config import settings

# `connect_args` is only needed for SQLite (allows use across threads)
connect_args = {"check_same_thread": False} if settings.DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(settings.DATABASE_URL, connect_args=connect_args)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """
    FastAPI dependency that yields a DB session per request
    and always closes it afterwards.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
