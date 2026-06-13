import re
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.models.database import get_db
from app.models.models import Product, SearchLog
from app.schemas.schemas import SearchQuery, SearchResult, ProductResponse

router = APIRouter()

# ── Keyword maps for parsing natural language queries ──
COLOR_KEYWORDS = [
    "red", "blue", "green", "black", "white", "yellow", "pink",
    "grey", "gray", "navy", "maroon", "purple", "orange", "beige", "brown"
]

CATEGORY_MAP = {
    "shirt": "tshirt", "t-shirt": "tshirt", "tshirt": "tshirt",
    "kurta": "kurta", "jeans": "jeans", "dress": "dress",
    "trouser": "trouser", "trousers": "trouser", "pant": "trouser",
    "jacket": "jacket", "saree": "saree", "lehenga": "lehenga",
    "top": "top", "shorts": "shorts", "skirt": "skirt",
    "sneaker": "footwear", "shoe": "footwear", "sandal": "footwear",
    "watch": "accessories", "bag": "bag", "handbag": "bag",
}

STYLE_KEYWORDS = ["casual", "formal", "ethnic", "western", "sporty", "party", "office"]


def parse_query(query: str) -> dict:
    q = query.lower()
    parsed = {"colors": [], "category": None, "max_price": None, "styles": [], "keywords": []}

    # extract price: "under 800", "below 1000", "less than 500"
    price_match = re.search(r"(?:under|below|less than|upto|up to)\s*₹?\s*(\d+)", q)
    if price_match:
        parsed["max_price"] = float(price_match.group(1))

    for color in COLOR_KEYWORDS:
        if color in q:
            parsed["colors"].append(color)

    for word, cat in CATEGORY_MAP.items():
        if word in q:
            parsed["category"] = cat
            break

    for style in STYLE_KEYWORDS:
        if style in q:
            parsed["styles"].append(style)

    # remaining words as generic keywords
    stop = {"under", "below", "less", "than", "for", "a", "the", "and", "with", "in", "get", "show", "me", "find"}
    parsed["keywords"] = [w for w in re.findall(r"\b[a-z]+\b", q)
                          if w not in stop and len(w) > 2
                          and w not in COLOR_KEYWORDS
                          and w not in STYLE_KEYWORDS]
    return parsed


def score_product(product: Product, parsed: dict) -> float:
    score = 0.0

    if parsed["category"] and parsed["category"].lower() in (product.category or "").lower():
        score += 3.0

    for color in parsed["colors"]:
        if any(color in c.lower() for c in (product.colors or [])):
            score += 2.0

    for style in parsed["styles"]:
        if any(style in t.lower() for t in (product.tags or [])):
            score += 1.5

    for kw in parsed["keywords"]:
        if kw in (product.name or "").lower():
            score += 1.0
        if any(kw in t.lower() for t in (product.tags or [])):
            score += 0.5

    # rating boost
    score += (product.rating or 0) * 0.2

    return round(score, 3)


@router.post("/", response_model=List[SearchResult])
def smart_search(payload: SearchQuery, db: Session = Depends(get_db)):
    parsed = parse_query(payload.query)

    products = db.query(Product).all()

    if parsed["max_price"]:
        products = [p for p in products if (p.price * (1 - (p.discount_percent or 0) / 100)) <= parsed["max_price"]]

    scored = []
    for p in products:
        s = score_product(p, parsed)
        if s > 0:
            scored.append({"product": p, "relevance_score": s})

    scored.sort(key=lambda x: x["relevance_score"], reverse=True)

    # Log search analytics
    log = SearchLog(
        query=payload.query,
        parsed_category=parsed["category"],
        parsed_colors=",".join(parsed["colors"]) if parsed["colors"] else None,
        result_count=len(scored),
        max_price_filter=parsed["max_price"]
    )
    db.add(log)
    db.commit()

    return scored[:payload.limit]


@router.get("/parse", summary="Debug: see how a query is parsed")
def debug_parse(q: str):
    return parse_query(q)
