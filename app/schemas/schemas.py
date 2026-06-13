from pydantic import BaseModel, Field, field_validator
from typing import List, Optional
from datetime import datetime


# ── Product ──────────────────────────────────────────────
class ProductCreate(BaseModel):
    name: str
    brand: str
    category: str
    sub_category: Optional[str] = ""
    price: float
    discount_percent: float = 0.0
    sizes: List[str]
    colors: List[str]
    tags: List[str]
    rating: float = 4.0
    stock: int = 100
    image_url: Optional[str] = ""


class ProductResponse(ProductCreate):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


# ── Search ───────────────────────────────────────────────
class SearchQuery(BaseModel):
    query: str = Field(..., example="red kurta under 800")
    limit: int = Field(10, ge=1, le=50)


class SearchResult(BaseModel):
    product: ProductResponse
    relevance_score: float


# ── Size Recommendation ───────────────────────────────────
class SizeInput(BaseModel):
    height_cm: float = Field(..., example=170)
    weight_kg: float = Field(..., example=65)
    category: str = Field(..., example="tshirt")


class SizeOutput(BaseModel):
    recommended_size: str
    confidence: float
    all_scores: dict


# ── Cart ─────────────────────────────────────────────────
class CartItem(BaseModel):
    product_id: int
    size: str
    quantity: int = 1


class CartRequest(BaseModel):
    items: List[CartItem]
    coupon_code: Optional[str] = None


class CartResponse(BaseModel):
    items: List[dict]
    subtotal: float
    discount: float
    total: float
    coupon_applied: bool


# ── Order ────────────────────────────────────────────────
class OrderResponse(BaseModel):
    order_id: str
    items: list
    total_amount: float
    discount_applied: float
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


# ── Returns ──────────────────────────────────────────────
class ReturnRequest(BaseModel):
    order_id: str
    product_id: int
    reason_text: str = Field(..., example="The shirt was too small and color was different")


class ReturnResponse(BaseModel):
    order_id: str
    product_id: int
    classified_reason: str
    confidence: float
    resolution_suggestion: str


# ── Reviews ──────────────────────────────────────────────
class ReviewCreate(BaseModel):
    reviewer_name: str
    rating: float
    review_text: Optional[str] = None

    @field_validator('rating')
    def rating_range(cls, v):
        if not (1.0 <= v <= 5.0):
            raise ValueError('Rating must be between 1.0 and 5.0')
        return v


class ReviewResponse(BaseModel):
    id: int
    product_id: int
    reviewer_name: str
    rating: float
    review_text: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class ProductWithRating(BaseModel):
    average_rating: float
    total_reviews: int
    reviews: List[ReviewResponse]
