from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from starlette.templating import Jinja2Templates
from sqlalchemy.orm import Session

from .database import SessionLocal, engine, Base
from . import models, schemas, crud

# Create tables on startup if they do not exist
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Todo App")

# Allow cross-origin if needed for future expansion
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static files and templates
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")


# Dependency to get DB session per request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


# API routes
@app.get("/api/todos", response_model=list[schemas.Todo])
def api_list_todos(db: Session = Depends(get_db)):
    return crud.list_todos(db)


@app.post("/api/todos", response_model=schemas.Todo, status_code=201)
def api_create_todo(payload: schemas.TodoCreate, db: Session = Depends(get_db)):
    return crud.create_todo(db, title=payload.title)


@app.patch("/api/todos/{todo_id}/toggle", response_model=schemas.Todo)
def api_toggle_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = crud.toggle_todo(db, todo_id)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo


@app.delete("/api/todos/{todo_id}", status_code=204)
def api_delete_todo(todo_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_todo(db, todo_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Todo not found")
    return None