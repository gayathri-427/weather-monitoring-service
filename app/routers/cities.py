"""
Part 1 of the assignment — the three REST endpoints:
  POST /cities
  GET  /cities
  GET  /cities/{city}/history
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/cities", tags=["Cities"])


@router.post("", response_model=schemas.CityOut, status_code=201)
def add_city(city_in: schemas.CityCreate, db: Session = Depends(get_db)):
    """Add a new city to be monitored."""
    existing = crud.get_city_by_name(db, city_in.city)
    if existing:
        raise HTTPException(status_code=400, detail=f"City '{city_in.city}' already exists")
    return crud.create_city(db, city_in)


@router.get("", response_model=list[schemas.CityOut])
def list_cities(db: Session = Depends(get_db)):
    """Return all configured cities."""
    return crud.get_all_cities(db)


@router.get("/{city}/history", response_model=list[schemas.WeatherHistoryOut])
def city_weather_history(city: str, db: Session = Depends(get_db)):
    """Return the weather history for the requested city."""
    city_obj = crud.get_city_by_name(db, city)
    if not city_obj:
        raise HTTPException(status_code=404, detail=f"City '{city}' is not monitored")
    return crud.get_weather_history_for_city(db, city)
