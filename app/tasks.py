from __future__ import annotations

import time
from typing import Optional

from huey import SqliteHuey
from sqlalchemy.orm import Session

from .database import SessionLocal
from . import models

# Use SQLite-backed Huey to avoid external broker dependencies
huey = SqliteHuey("app_huey", filename="huey.db")


@huey.task()
def process_item_task(item_id: int) -> Optional[str]:
    db: Session = SessionLocal()
    try:
        item: Optional[models.Item] = db.get(models.Item, item_id)
        if item is None:
            return None

        item.status = "processing"
        db.add(item)
        db.commit()

        # Simulate long-running work
        time.sleep(2)

        # Example processing result
        item.result = f"Processed item {item_id}: {item.name.upper()}"
        item.status = "done"
        db.add(item)
        db.commit()

        return item.result
    finally:
        db.close()