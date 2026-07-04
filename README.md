# Weather Monitoring Service

FastAPI + Celery + Redis based service that periodically fetches weather data
for configured cities from the [Open-Meteo](https://open-meteo.com/) public API
and stores it in a database.

## Project Structure

```
weather_monitoring/
├── app/
│   ├── __init__.py
│   ├── main.py            # FastAPI entrypoint
│   ├── config.py          # Central configuration (reads .env)
│   ├── database.py        # SQLAlchemy engine/session
│   ├── models.py          # ORM models: MonitoredCity, WeatherHistory
│   ├── schemas.py         # Pydantic request/response schemas
│   ├── crud.py            # DB access functions
│   ├── celery_app.py      # Celery instance + beat schedule
│   ├── tasks.py           # Scheduled task: fetch + store weather
│   └── routers/
│       ├── __init__.py
│       └── cities.py      # POST /cities, GET /cities, GET /cities/{city}/history
├── requirements.txt
├── .env
├── Weather_Monitoring.postman_collection.json
└── README.md
```

## 1. Project Setup

```bash
# Clone / unzip the project, then move into it
cd weather_monitoring

# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

## 2. Install Dependencies

```bash
pip install -r requirements.txt
```

## 3. Configuration

```bash
cp .env.example .env
```

Open `.env` and adjust values if needed (defaults work out of the box with
SQLite + a local Redis on port 6379). All settings are loaded centrally in
`app/config.py`.

## 4. Database Setup

Default database is **SQLite** (`weather.db`) — no manual setup needed;
tables are created automatically the first time you run the FastAPI app
(see `Base.metadata.create_all()` in `app/main.py`).

**If you prefer PostgreSQL:**
1. Create a database: `createdb weather_db`
2. In `.env`, set:
   ```
   DATABASE_URL=postgresql://<user>:<password>@localhost:5432/weather_db
   ```
3. `pip install psycopg2-binary`

## 5. Redis Setup

Celery needs Redis as the message broker.

**Option A — Docker (recommended, fastest):**
```bash
docker run -d --name redis -p 6379:6379 redis
```

**Option B — Install locally:**
```bash
# Ubuntu/Debian
sudo apt-get install redis-server
sudo service redis-server start

# Mac
brew install redis
brew services start redis
```

Verify it's running:
```bash
redis-cli ping
# should reply: PONG
```

## 6. Running the FastAPI Application

```bash
uvicorn app.main:app --reload
```

- App: http://127.0.0.1:8000
- Swagger docs: http://127.0.0.1:8000/docs

## 7. Running the Celery Worker

Open a **new terminal**, activate the venv again, then:

```bash
celery -A app.celery_app.celery_app worker --loglevel=info
```

This process actually **executes** the weather-fetch task when triggered.

## 8. Running the Scheduled Task (Celery Beat)

Open **another new terminal**, activate the venv again, then:

```bash
celery -A app.celery_app.celery_app beat --loglevel=info
```

This process **triggers** `fetch_weather_for_all_cities` every 60 seconds
(configurable via `WEATHER_FETCH_INTERVAL_SECONDS` in `.env`), which the
worker (step 7) then picks up and executes.

> You need **3 terminals running at the same time**: FastAPI (step 6),
> Celery worker (step 7), Celery beat (step 8). Redis (step 5) must also be
> running in the background.

## 9. Testing the APIs

**Using curl:**

```bash
# Add a city
curl -X POST http://127.0.0.1:8000/cities \
  -H "Content-Type: application/json" \
  -d '{"city": "Mumbai", "latitude": 19.0760, "longitude": 72.8777}'

# List cities
curl http://127.0.0.1:8000/cities

# Get weather history for a city
curl http://127.0.0.1:8000/cities/Mumbai/history
```

**Using Postman:**
Import `Weather_Monitoring.postman_collection.json` into Postman and run the
3 requests (Add City → List Cities → Weather History).

**Using Swagger UI:**
Go to http://127.0.0.1:8000/docs and try out each endpoint interactively.

After adding a city, wait ~60 seconds for the Celery beat + worker to fetch
and store the first weather record, then call the history endpoint again.
