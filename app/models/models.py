from sqlalchemy import Column, Integer, String, Float, JSON, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.models.database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    brand = Column(String, index=True)
    category = Column(String, index=True)
    sub_category = Column(String)
    price = Column(Float)
    discount_percent = Column(Float, default=0.0)
    sizes = Column(JSON)          # ["S","M","L","XL"]
    colors = Column(JSON)         # ["red","blue"]
    tags = Column(JSON)           # ["casual","cotton","summer"]
    rating = Column(Float, default=4.0)
    stock = Column(Integer, default=100)
    image_url = Column(String, default="")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    reviews = relationship("Review", back_populates="product")


class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), index=True, nullable=False)
    reviewer_name = Column(String, nullable=False)
    rating = Column(Float, nullable=False)
    review_text = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    product = relationship("Product", back_populates="reviews")


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(String, unique=True, index=True)
    items = Column(JSON)          # [{"product_id": 1, "size": "M", "qty": 2}]
    total_amount = Column(Float)
    discount_applied = Column(Float, default=0.0)
    status = Column(String, default="placed")
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class SearchLog(Base):
    __tablename__ = "search_logs"

    id = Column(Integer, primary_key=True, index=True)
    query = Column(String, nullable=False)
    parsed_category = Column(String, nullable=True)
    parsed_colors = Column(String, nullable=True)
    result_count = Column(Integer, nullable=False)
    max_price_filter = Column(Float, nullable=True)
    searched_at = Column(DateTime(timezone=True), server_default=func.now())
