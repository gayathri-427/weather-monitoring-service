"""
SQLAlchemy ORM models — mirror the DB schema given in the assignment PDF.
"""

from datetime import datetime

from sqlalchemy import Column, Integer, String, Float, DateTime

from app.database import Base


class MonitoredCity(Base):
    __tablename__ = "monitored_cities"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    city = Column(String(100), nullable=False, unique=True, index=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class WeatherHistory(Base):
    __tablename__ = "weather_history"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    city = Column(String(100), nullable=False, index=True)
    temperature = Column(Float, nullable=False)
    wind_speed = Column(Float, nullable=False)
    weather_code = Column(Integer, nullable=False)
    fetched_at = Column(DateTime, default=datetime.utcnow)
