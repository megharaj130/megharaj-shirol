from typing import Iterable
from sqlalchemy.orm import Session

from . import models


def list_todos(db: Session) -> list[models.Todo]:
    return db.query(models.Todo).order_by(models.Todo.created_at.desc()).all()


def create_todo(db: Session, title: str) -> models.Todo:
    todo = models.Todo(title=title)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo


def toggle_todo(db: Session, todo_id: int) -> models.Todo:
    todo = db.get(models.Todo, todo_id)
    if todo is None:
        return None
    todo.completed = not todo.completed
    db.commit()
    db.refresh(todo)
    return todo


def delete_todo(db: Session, todo_id: int) -> bool:
    todo = db.get(models.Todo, todo_id)
    if todo is None:
        return False
    db.delete(todo)
    db.commit()
    return True