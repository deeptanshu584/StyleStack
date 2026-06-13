# StyleStack API 🛍️

A production-style fashion e-commerce backend inspired by Myntra's architecture — built with **FastAPI**, **SQLAlchemy**, and **scikit-learn**.

---

## Features

| Module | Description |
|---|---|
| **Product Catalog** | Full CRUD with filtering, pagination, stock tracking |
| **Smart Search** | Natural language query parsing — *"red kurta under 800"* |
| **Size Recommendation** | ML model (KNN) trained on body measurements → size prediction |
| **Cart & Orders** | Cart preview, coupon codes, order placement with stock deduction |
| **Return Classifier** | NLP model (TF-IDF + Logistic Regression) classifies return reasons |

---

## Tech Stack

- **FastAPI** — async REST framework with auto-generated Swagger docs
- **SQLAlchemy + SQLite** — ORM-based data layer
- **scikit-learn** — KNN for size recommendation, Logistic Regression for return classification
- **Pydantic v2** — request/response validation
- **Render** — cloud deployment

---

## Quick Start

```bash
# 1. Clone and install
git clone https://github.com/your-username/stylestack-api
cd stylestack-api
pip install -r requirements.txt

# 2. Seed the database with 100 mock products
python scripts/seed_data.py

# 3. Run the server
uvicorn main:app --reload
```

Visit **http://localhost:8000/docs** for the interactive Swagger UI.

---

## API Endpoints

### Products
```
GET    /products/              # List with filters (category, brand, price, size, rating)
POST   /products/              # Create product
GET    /products/{id}          # Get by ID
PUT    /products/{id}          # Update
DELETE /products/{id}          # Delete
```

### Search
```
POST   /search/                # Natural language search
GET    /search/parse?q=...     # Debug: see how a query is parsed
```

Example search request:
```json
{
  "query": "red kurta under 800",
  "limit": 10
}
```

### Recommendations
```
POST   /recommend/size         # Predict clothing size from body measurements
POST   /recommend/size/retrain # Retrain the KNN model
```

Example:
```json
{
  "height_cm": 172,
  "weight_kg": 68,
  "category": "tshirt"
}
```

### Cart & Orders
```
POST   /cart/preview           # Preview cart with pricing + coupon
POST   /cart/checkout          # Place order, deduct stock
GET    /cart/{order_id}        # Fetch order details
```

Available coupons: `MYNTRA10`, `STYLE20`, `FIRST50`, `FLAT100`

### Returns
```
POST   /returns/classify       # Classify return reason using ML
POST   /returns/retrain        # Retrain the classifier
```

Return categories: `wrong_size`, `quality_issue`, `not_as_described`, `late_delivery`, `wrong_item`, `changed_mind`

---

## ML Models

### Size Recommender (`/recommend/size`)
- Algorithm: **K-Nearest Neighbors** with StandardScaler
- Features: height (cm), weight (kg)
- Labels: XS, S, M, L, XL, XXL (or waist sizes for jeans)
- Trained on synthetic data with per-category size boundaries + noise augmentation
- Auto-trains and pickles model on first request

### Return Classifier (`/returns/classify`)
- Algorithm: **TF-IDF Vectorizer + Logistic Regression pipeline**
- Input: free-text return reason
- Output: category + confidence score + resolution suggestion
- Auto-trains on first request

---

## Project Structure

```
stylestack/
├── main.py                    # FastAPI app, routers, CORS
├── requirements.txt
├── render.yaml                # Render deployment config
├── app/
│   ├── models/
│   │   ├── database.py        # SQLAlchemy engine + session
│   │   └── models.py          # Product, Order ORM models
│   ├── schemas/
│   │   └── schemas.py         # Pydantic request/response schemas
│   ├── routers/
│   │   ├── products.py        # CRUD endpoints
│   │   ├── search.py          # NLP search
│   │   ├── recommend.py       # Size ML model
│   │   ├── cart.py            # Cart + orders
│   │   └── returns.py         # Return classifier
│   └── ml/                    # Pickled models (auto-generated)
└── scripts/
    └── seed_data.py           # Seeds 100 mock products
```

---

## Deployment (Render)

1. Push to GitHub
2. Go to [render.com](https://render.com) → New Web Service → Connect repo
3. Render auto-detects `render.yaml` — click **Deploy**
4. Your API will be live at `https://stylestack-api.onrender.com`

---

## Author

Built by **Deeptanshu** as a portfolio project demonstrating backend API design and applied ML integration in a fashion e-commerce context.
