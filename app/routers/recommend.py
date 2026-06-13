import os
import pickle
import numpy as np
from fastapi import APIRouter
from app.schemas.schemas import SizeInput, SizeOutput

router = APIRouter()

MODEL_PATH = "app/ml/size_model.pkl"

# ── Size boundaries per category (height_cm, weight_kg → size) ─────────────
# These act as training data heuristics for a simple KNN model
SIZE_RULES = {
    "tshirt":  [(155, 45, "XS"), (160, 55, "S"), (165, 65, "M"), (172, 75, "L"), (178, 85, "XL"), (185, 95, "XXL")],
    "kurta":   [(152, 45, "XS"), (158, 52, "S"), (164, 60, "M"), (170, 70, "L"), (176, 82, "XL"), (182, 92, "XXL")],
    "jeans":   [(155, 48, "28"), (160, 57, "30"), (165, 65, "32"), (172, 74, "34"), (178, 83, "36"), (185, 93, "38")],
    "dress":   [(152, 44, "XS"), (158, 52, "S"), (164, 60, "M"), (170, 70, "L"), (176, 80, "XL"), (182, 90, "XXL")],
    "default": [(155, 45, "XS"), (160, 55, "S"), (165, 65, "M"), (172, 75, "L"), (178, 85, "XL"), (185, 95, "XXL")],
}


def build_and_save_model():
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.preprocessing import StandardScaler
    from sklearn.pipeline import Pipeline

    all_X, all_y, all_cats = [], [], []
    for cat, rules in SIZE_RULES.items():
        for h, w, size in rules:
            # add small noise to create a richer training set
            for _ in range(20):
                noise_h = h + np.random.uniform(-4, 4)
                noise_w = w + np.random.uniform(-4, 4)
                all_X.append([noise_h, noise_w])
                all_y.append(size)
                all_cats.append(cat)

    X = np.array(all_X)
    y = np.array(all_y)

    model = Pipeline([
        ("scaler", StandardScaler()),
        ("knn", KNeighborsClassifier(n_neighbors=5, weights="distance")),
    ])
    model.fit(X, y)

    os.makedirs("app/ml", exist_ok=True)
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)
    return model


def load_model():
    if os.path.exists(MODEL_PATH):
        with open(MODEL_PATH, "rb") as f:
            return pickle.load(f)
    return build_and_save_model()


_model = None


def get_model():
    global _model
    if _model is None:
        _model = load_model()
    return _model


@router.post("/size", response_model=SizeOutput)
def recommend_size(data: SizeInput):
    model = get_model()
    X = np.array([[data.height_cm, data.weight_kg]])
    predicted = model.predict(X)[0]

    # get class probabilities for confidence
    proba = model.predict_proba(X)[0]
    classes = model.classes_
    scores = {cls: round(float(p), 3) for cls, p in zip(classes, proba)}
    confidence = round(float(max(proba)), 3)

    return SizeOutput(
        recommended_size=predicted,
        confidence=confidence,
        all_scores=scores,
    )


@router.post("/size/retrain", summary="Retrain the size model")
def retrain_model():
    global _model
    _model = build_and_save_model()
    return {"message": "Size recommendation model retrained successfully"}
