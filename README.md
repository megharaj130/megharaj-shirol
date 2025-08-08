# Python Fullstack Example: FastAPI + SQLite + Huey

This example app includes:

- FastAPI backend with REST endpoints
- SQLite database using SQLAlchemy
- Background worker using Huey (SQLite-backed, no external broker)
- Minimal static frontend (vanilla HTML/JS)

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run

Start the API server:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

In another terminal, start the Huey consumer:

```bash
huey_consumer.py app.tasks.huey | cat
```

Open the app:

- http://localhost:8000/

## API

- `GET /api/items` — list items
- `POST /api/items` — create item and enqueue background processing
- `GET /api/items/{id}` — get item by id

Example:

```bash
curl -X POST http://localhost:8000/api/items \
  -H 'Content-Type: application/json' \
  -d '{"name":"example","description":"demo"}'
```

## Notes

- Huey is configured with `SqliteHuey` storing state in `huey.db`.
- Application data is stored in `app.db` (SQLite file) at the project root.