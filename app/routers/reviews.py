from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.models.database import get_db
from app.models.models import Product, Review
from app.schemas.schemas import ReviewCreate, ReviewResponse, ProductWithRating
from sqlalchemy import func

router = APIRouter()


@router.post("/{product_id}", response_model=ReviewResponse, status_code=status.HTTP_201_CREATED)
def create_review(product_id: int, review: ReviewCreate, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    new_review = Review(**review.model_dump(), product_id=product_id)
    db.add(new_review)
    db.commit()
    db.refresh(new_review)

    # Recalculate average rating
    all_reviews = db.query(Review).filter(Review.product_id == product_id).all()
    avg_rating = sum(r.rating for r in all_reviews) / len(all_reviews)
    product.rating = avg_rating
    db.commit()

    return new_review


@router.get("/{product_id}", response_model=List[ReviewResponse])
def get_product_reviews(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return db.query(Review).filter(Review.product_id == product_id).order_by(Review.created_at.desc()).all()


@router.get("/{product_id}/summary", response_model=ProductWithRating)
def get_product_summary(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    all_reviews = db.query(Review).filter(Review.product_id == product_id).order_by(Review.created_at.desc()).all()
    total_reviews = len(all_reviews)
    avg_rating = round(sum(r.rating for r in all_reviews) / total_reviews, 2) if total_reviews > 0 else 0.0

    return {
        "average_rating": avg_rating,
        "total_reviews": total_reviews,
        "reviews": all_reviews
    }


@router.delete("/{review_id}/delete")
def delete_review(review_id: int, db: Session = Depends(get_db)):
    review = db.query(Review).filter(Review.id == review_id).first()
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")

    product_id = review.product_id
    db.delete(review)
    db.commit()

    # Recalculate rating
    all_reviews = db.query(Review).filter(Review.product_id == product_id).all()
    product = db.query(Product).filter(Product.id == product_id).first()
    if product:
        if not all_reviews:
            product.rating = 4.0
        else:
            product.rating = sum(r.rating for r in all_reviews) / len(all_reviews)
        db.commit()

    return {"message": "Review deleted, product rating updated"}


@router.get("/recent")
def get_recent_reviews(db: Session = Depends(get_db)):
    recent_reviews = db.query(Review, Product.name).join(Product, Review.product_id == Product.id).order_by(Review.created_at.desc()).limit(10).all()

    return [
        {
            "reviewer_name": r.Review.reviewer_name,
            "rating": r.Review.rating,
            "review_text": r.Review.review_text,
            "product_name": r.name,
            "created_at": r.Review.created_at
        }
        for r in recent_reviews
    ]
