"""
FastAPI application entrypoint.
Run with: uvicorn app.main:app --reload
"""

from fastapi import FastAPI

from app.database import Base, engine
from app.routers import cities

# Create tables on startup if they don't already exist
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Weather Monitoring Service",
    description="FastAPI + Celery + Redis scheduled weather monitoring assignment",
    version="1.0.0",
)

app.include_router(cities.router)


@app.get("/")
def root():
    return {"message": "Weather Monitoring Service is running. See /docs for API docs."}
