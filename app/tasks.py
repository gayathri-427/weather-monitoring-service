"""
Part 2 of the assignment — the scheduled Celery task.

Every run:
  1. Reads all cities from the DB.
  2. Calls Open-Meteo for each city's current weather.
  3. Stores the result in weather_history.
"""

import logging

import requests

from app import crud
from app.celery_app import celery_app
from app.config import settings
from app.database import SessionLocal

logger = logging.getLogger(__name__)


def fetch_current_weather(latitude: float, longitude: float) -> dict:
    """Call Open-Meteo and return the 'current_weather' block."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": "true",
    }
    response = requests.get(settings.OPEN_METEO_BASE_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    return data["current_weather"]


@celery_app.task(name="app.tasks.fetch_weather_for_all_cities")
def fetch_weather_for_all_cities():
    """
    Celery Beat calls this once every WEATHER_FETCH_INTERVAL_SECONDS (default 60s).
    Opens its own DB session because this runs in a separate worker process,
    not inside a FastAPI request.
    """
    db = SessionLocal()
    processed = 0
    try:
        cities = crud.get_all_cities(db)
        for city in cities:
            try:
                weather = fetch_current_weather(city.latitude, city.longitude)
                crud.create_weather_record(
                    db,
                    city=city.city,
                    temperature=weather["temperature"],
                    wind_speed=weather["windspeed"],
                    weather_code=weather["weathercode"],
                )
                processed += 1
                logger.info("Stored weather for %s", city.city)
            except Exception as exc:  # keep looping even if one city's API call fails
                logger.error("Failed to fetch weather for %s: %s", city.city, exc)
    finally:
        db.close()

    return {"cities_processed": processed}
