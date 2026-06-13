import uuid
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.models.models import Product, Order
from app.schemas.schemas import CartRequest, CartResponse, OrderResponse

router = APIRouter()

COUPONS = {
    "MYNTRA10": 10,
    "STYLE20": 20,
    "FIRST50": 50,
    "FLAT100": None,  # flat discount handled separately
}


@router.post("/preview", response_model=CartResponse)
def preview_cart(request: CartRequest, db: Session = Depends(get_db)):
    enriched_items = []
    subtotal = 0.0

    for item in request.items:
        product = db.query(Product).filter(Product.id == item.product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail=f"Product {item.product_id} not found")
        if item.size not in (product.sizes or []):
            raise HTTPException(status_code=400, detail=f"Size {item.size} not available for product {item.product_id}")
        if product.stock < item.quantity:
            raise HTTPException(status_code=400, detail=f"Insufficient stock for product {item.product_id}")

        effective_price = product.price * (1 - (product.discount_percent or 0) / 100)
        line_total = effective_price * item.quantity
        subtotal += line_total

        enriched_items.append({
            "product_id": product.id,
            "name": product.name,
            "brand": product.brand,
            "size": item.size,
            "quantity": item.quantity,
            "unit_price": round(effective_price, 2),
            "line_total": round(line_total, 2),
        })

    discount = 0.0
    coupon_applied = False

    if request.coupon_code:
        code = request.coupon_code.upper()
        if code in COUPONS:
            coupon_applied = True
            if code == "FLAT100":
                discount = min(100.0, subtotal)
            else:
                discount = round(subtotal * COUPONS[code] / 100, 2)
        else:
            raise HTTPException(status_code=400, detail="Invalid coupon code")

    return CartResponse(
        items=enriched_items,
        subtotal=round(subtotal, 2),
        discount=discount,
        total=round(subtotal - discount, 2),
        coupon_applied=coupon_applied,
    )


@router.post("/checkout", response_model=OrderResponse, status_code=201)
def place_order(request: CartRequest, db: Session = Depends(get_db)):
    cart = preview_cart(request, db)  # reuse validation

    order_id = f"SS-{uuid.uuid4().hex[:8].upper()}"
    order = Order(
        order_id=order_id,
        items=cart.items,
        total_amount=cart.total,
        discount_applied=cart.discount,
        status="placed",
    )
    db.add(order)

    # deduct stock
    for item in request.items:
        product = db.query(Product).filter(Product.id == item.product_id).first()
        product.stock -= item.quantity

    db.commit()
    db.refresh(order)
    return order


@router.get("/{order_id}", response_model=OrderResponse)
def get_order(order_id: str, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.order_id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order
