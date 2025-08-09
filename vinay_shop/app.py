from datetime import datetime
from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from models import db, Product, Order, OrderItem, init_db


def create_app() -> Flask:
    app = Flask(__name__, static_folder="static", template_folder="templates")
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///vinay_shop.sqlite3"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = "change-me"

    db.init_app(app)
    CORS(app)

    with app.app_context():
        init_db()

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/api/products")
    def get_products():
        products = Product.query.order_by(Product.id.asc()).all()
        return jsonify([product.to_dict() for product in products])

    @app.post("/api/orders")
    def create_order():
        payload = request.get_json(silent=True) or {}
        customer_name = (payload.get("customerName") or "").strip()
        customer_email = (payload.get("customerEmail") or "").strip()
        items = payload.get("items") or []

        if not items:
            return jsonify({"error": "Cart is empty"}), 400

        order = Order(
            customer_name=customer_name,
            customer_email=customer_email,
            created_at=datetime.utcnow(),
        )
        db.session.add(order)

        total_amount = 0.0
        for item in items:
            product_id = item.get("productId")
            quantity = int(item.get("quantity") or 0)
            if quantity <= 0:
                continue

            product = Product.query.get(product_id)
            if not product:
                continue

            line_total = product.price * quantity
            total_amount += line_total

            db.session.add(
                OrderItem(
                    order=order,
                    product=product,
                    quantity=quantity,
                    unit_price=product.price,
                )
            )

        order.total_amount = float(round(total_amount, 2))
        db.session.commit()

        return jsonify(
            {
                "message": "Order placed successfully",
                "orderId": order.id,
                "totalAmount": order.total_amount,
            }
        ), 201

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=5000, debug=True)