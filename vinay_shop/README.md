# Vinay Shop

A simple online shopping website using HTML, CSS, JavaScript (frontend) and Python Flask (backend) with SQLite database.

## Run locally

```bash
cd vinay_shop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open `http://localhost:5000`.

## API
- `GET /api/products` – list products
- `POST /api/orders` – create order

Example payload:
```json
{
  "customerName": "Vinay",
  "customerEmail": "vinay@example.com",
  "items": [ { "productId": 1, "quantity": 2 } ]
}
```