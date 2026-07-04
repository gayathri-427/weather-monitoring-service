"""
CRUD (Create/Read) helper functions — all raw DB operations live here,
keeping routers/tasks thin and focused on their own job.
"""

from sqlalchemy.orm import Session

from app import models, schemas


def create_city(db: Session, city_in: schemas.CityCreate) -> models.MonitoredCity:
    db_city = models.MonitoredCity(
        city=city_in.city,
        latitude=city_in.latitude,
        longitude=city_in.longitude,
    )
    db.add(db_city)
    db.commit()
    db.refresh(db_city)
    return db_city


def get_city_by_name(db: Session, city_name: str) -> models.MonitoredCity | None:
    return db.query(models.MonitoredCity).filter(models.MonitoredCity.city == city_name).first()


def get_all_cities(db: Session) -> list[models.MonitoredCity]:
    return db.query(models.MonitoredCity).all()


def create_weather_record(
    db: Session,
    city: str,
    temperature: float,
    wind_speed: float,
    weather_code: int,
) -> models.WeatherHistory:
    record = models.WeatherHistory(
        city=city,
        temperature=temperature,
        wind_speed=wind_speed,
        weather_code=weather_code,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_weather_history_for_city(db: Session, city_name: str) -> list[models.WeatherHistory]:
    return (
        db.query(models.WeatherHistory)
        .filter(models.WeatherHistory.city == city_name)
        .order_by(models.WeatherHistory.fetched_at.desc())
        .all()
    )
