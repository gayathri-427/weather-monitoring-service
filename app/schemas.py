"""
Pydantic schemas — define the shape of request bodies and API responses.
Keeping these separate from ORM models (models.py) is standard FastAPI practice.
"""

from datetime import datetime
from pydantic import BaseModel, ConfigDict


# ---------- City schemas ----------

class CityCreate(BaseModel):
    city: str
    latitude: float
    longitude: float


class CityOut(BaseModel):
    id: int
    city: str
    latitude: float
    longitude: float
    created_at: datetime

    # allows Pydantic to read data straight from SQLAlchemy objects
    model_config = ConfigDict(from_attributes=True)


# ---------- Weather history schemas ----------

class WeatherHistoryOut(BaseModel):
    id: int
    city: str
    temperature: float
    wind_speed: float
    weather_code: int
    fetched_at: datetime

    model_config = ConfigDict(from_attributes=True)
