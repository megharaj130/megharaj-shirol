# FastAPI Todo App

A minimal full-stack Python app with a FastAPI backend, SQLite database (SQLAlchemy), and a simple HTML frontend served with Jinja2 templates.

## Quickstart

1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
./.venv/bin/pip install --upgrade pip
./.venv/bin/pip install -r requirements.txt
```

2. Run the app:

```bash
./.venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

3. Open the app:

- http://localhost:8000/

## Project Structure

- `app/main.py`: FastAPI app and routes
- `app/models.py`: SQLAlchemy models
- `app/schemas.py`: Pydantic schemas
- `app/crud.py`: Database CRUD functions
- `app/database.py`: Database engine and session
- `app/templates/`: HTML templates
- `app/static/`: Static assets (CSS)

## Database

- SQLite database file lives at `app/app.db`.

## API

- `GET /api/todos` list todos
- `POST /api/todos` create todo `{ "title": "..." }`
- `PATCH /api/todos/{id}/toggle` toggle completion
- `DELETE /api/todos/{id}` delete todo