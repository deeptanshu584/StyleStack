import os
import pickle
import numpy as np
from fastapi import APIRouter
from app.schemas.schemas import ReturnRequest, ReturnResponse

router = APIRouter()

MODEL_PATH = "app/ml/returns_model.pkl"

RETURN_CATEGORIES = {
    "wrong_size": {
        "keywords": ["small", "large", "tight", "loose", "size", "fit", "fitting", "fitted", "short", "long", "big"],
        "resolution": "Please use our size recommendation tool before reordering. A free size exchange has been initiated.",
    },
    "quality_issue": {
        "keywords": ["quality", "fabric", "stitching", "stitch", "torn", "ripped", "damaged", "defect", "broken", "bad", "poor", "cheap"],
        "resolution": "We apologize for the quality issue. A full refund has been processed and the seller has been notified.",
    },
    "not_as_described": {
        "keywords": ["color", "colour", "different", "photo", "image", "picture", "description", "expected", "looked", "shown", "display"],
        "resolution": "Our team will review the product listing. A full refund or replacement has been initiated.",
    },
    "late_delivery": {
        "keywords": ["late", "delay", "delayed", "slow", "delivery", "arrived", "shipping", "weeks", "days"],
        "resolution": "We're sorry for the delay. A delivery complaint has been logged and a voucher will be issued.",
    },
    "wrong_item": {
        "keywords": ["wrong", "different product", "sent", "received", "ordered", "instead", "mistake", "incorrect"],
        "resolution": "A pickup has been scheduled and the correct item will be dispatched within 2 business days.",
    },
    "changed_mind": {
        "keywords": ["don't like", "don't want", "changed", "mind", "not needed", "decided", "anymore", "want"],
        "resolution": "Return request accepted. Please ensure the product is unused with original tags for a full refund.",
    },
}


def build_and_save_classifier():
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import Pipeline

    training_data = []
    labels = []

    samples = {
        "wrong_size": [
            "the shirt was too small", "size is too large for me", "very tight fit",
            "the pants are way too long", "doesn't fit properly", "size M is actually XL here",
            "too big around the waist", "sleeves are short", "very loose fitting",
            "the size chart was wrong", "XL feels like a L", "doesn't fit my body",
        ],
        "quality_issue": [
            "very poor quality fabric", "stitching came apart after one wash",
            "the material is cheap", "got a defective piece", "color faded immediately",
            "broken zipper", "fabric is rough and uncomfortable", "torn at the seam",
            "bad quality not worth the price", "material is thin and transparent",
        ],
        "not_as_described": [
            "color is completely different from photo", "looks nothing like the image",
            "the actual color is darker than shown", "not as shown in the picture",
            "description was misleading", "expected blue got green",
            "print is different from website", "not matching the display image",
        ],
        "late_delivery": [
            "package arrived 2 weeks late", "very delayed delivery",
            "shipping took too long", "arrived after the event",
            "estimated 3 days but took 2 weeks", "delayed beyond acceptable time",
        ],
        "wrong_item": [
            "received completely wrong product", "sent a different item",
            "I ordered a kurta but received a shirt", "wrong color was sent",
            "this is not what I ordered", "incorrect item in the package",
        ],
        "changed_mind": [
            "I don't need it anymore", "changed my mind about this purchase",
            "decided not to keep it", "don't want it now", "no longer required",
        ],
    }

    for label, texts in samples.items():
        for text in texts:
            training_data.append(text)
            labels.append(label)

    model = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), max_features=500)),
        ("clf", LogisticRegression(max_iter=1000, C=1.0)),
    ])
    model.fit(training_data, labels)

    os.makedirs("app/ml", exist_ok=True)
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)
    return model


def load_classifier():
    if os.path.exists(MODEL_PATH):
        with open(MODEL_PATH, "rb") as f:
            return pickle.load(f)
    return build_and_save_classifier()


_clf = None


def get_classifier():
    global _clf
    if _clf is None:
        _clf = load_classifier()
    return _clf


@router.post("/classify", response_model=ReturnResponse)
def classify_return(request: ReturnRequest):
    clf = get_classifier()
    predicted = clf.predict([request.reason_text])[0]
    proba = clf.predict_proba([request.reason_text])[0]
    confidence = round(float(max(proba)), 3)

    resolution = RETURN_CATEGORIES.get(predicted, {}).get(
        "resolution", "Return request accepted. Refund will be processed within 5-7 business days."
    )

    return ReturnResponse(
        order_id=request.order_id,
        product_id=request.product_id,
        classified_reason=predicted,
        confidence=confidence,
        resolution_suggestion=resolution,
    )


@router.post("/retrain", summary="Retrain the returns classifier")
def retrain_classifier():
    global _clf
    _clf = build_and_save_classifier()
    return {"message": "Returns classifier retrained successfully"}
