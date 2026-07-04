"""
Celery application instance + beat schedule.

Two processes read this file:
  1. `celery -A app.celery_app.celery_app worker`  -> executes tasks
  2. `celery -A app.celery_app.celery_app beat`     -> triggers tasks on schedule

Together they implement Part 2 of the assignment: a task that runs every 1 minute.
"""

from celery import Celery
from celery.schedules import schedule

from app.config import settings

celery_app = Celery(
    "weather_monitoring",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND,
    include=["app.tasks"],  # module where @celery_app.task functions live
)

celery_app.conf.update(
    
    enable_utc=True,
)

# ---- Periodic task schedule (Celery Beat) ----
celery_app.conf.beat_schedule = {
    "fetch-weather-every-minute": {
        "task": "app.tasks.fetch_weather_for_all_cities",
        "schedule": schedule(run_every=settings.WEATHER_FETCH_INTERVAL_SECONDS),  # 60 seconds
    },
}
