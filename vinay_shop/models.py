from __future__ import annotations
from datetime import datetime
from typing import List, Dict, Any
from flask_sqlalchemy import SQLAlchemy


db: SQLAlchemy = SQLAlchemy()


class Product(db.Model):
    __tablename__ = "products"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=True)
    price = db.Column(db.Float, nullable=False)
    image_url = db.Column(db.String(255), nullable=True)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description or "",
            "price": float(self.price),
            "imageUrl": self.image_url or "",
        }


class Order(db.Model):
    __tablename__ = "orders"

    id = db.Column(db.Integer, primary_key=True)
    customer_name = db.Column(db.String(120), nullable=True)
    customer_email = db.Column(db.String(200), nullable=True)
    total_amount = db.Column(db.Float, default=0.0, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    items = db.relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")


class OrderItem(db.Model):
    __tablename__ = "order_items"

    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey("orders.id"), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey("products.id"), nullable=False)
    quantity = db.Column(db.Integer, nullable=False, default=1)
    unit_price = db.Column(db.Float, nullable=False)

    order = db.relationship("Order", back_populates="items")
    product = db.relationship("Product")


SEED_PRODUCTS: List[dict] = [
    {
        "name": "Classic Tee",
        "description": "Soft cotton T-shirt in classic fit.",
        "price": 19.99,
        "image_url": "https://images.unsplash.com/photo-1512436991641-6745cdb1723f?w=800",
    },
    {
        "name": "Denim Jeans",
        "description": "Slim fit denim jeans with stretch.",
        "price": 49.99,
        "image_url": "https://images.unsplash.com/photo-1512436991641-6745cdb1723f?w=801",
    },
    {
        "name": "Running Shoes",
        "description": "Lightweight breathable running shoes.",
        "price": 79.99,
        "image_url": "https://images.unsplash.com/photo-1528701800489-20be3c0c28c7?w=800",
    },
    {
        "name": "Backpack",
        "description": "Durable backpack with laptop sleeve.",
        "price": 39.99,
        "image_url": "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?w=800",
    },
]


def init_db() -> None:
    db.create_all()

    if Product.query.count() == 0:
        for p in SEED_PRODUCTS:
            db.session.add(Product(**p))
        db.session.commit()