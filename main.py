from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, FileResponse
from app.routers import products, search, recommend, cart, returns, reviews, analytics
from app.models.database import Base, engine
import os

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="StyleStack API",
    description="A Myntra-style fashion e-commerce backend with ML-powered features",
    version="1.0.0",
    contact={"name": "Deeptanshu", "url": "https://github.com/deeptanshu"},
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(products.router, prefix="/products", tags=["Products"])
app.include_router(search.router, prefix="/search", tags=["Search"])
app.include_router(recommend.router, prefix="/recommend", tags=["Recommendations"])
app.include_router(cart.router, prefix="/cart", tags=["Cart"])
app.include_router(returns.router, prefix="/returns", tags=["Returns"])
app.include_router(reviews.router, prefix="/reviews", tags=["Reviews"])
app.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])


@app.get("/", response_class=HTMLResponse, tags=["Frontend"])
def read_root():
    if os.path.exists("frontend.html"):
        with open("frontend.html", "r", encoding="utf-8") as f:
            return f.read()
    return {"message": "frontend.html not found, but StyleStack API is running", "docs": "/docs"}


@app.get("/health", tags=["Health"])
def health():
    return {"status": "ok"}
