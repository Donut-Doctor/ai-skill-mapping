# backend/services/prediction.py
import os
import joblib
import numpy as np

# load artifacts (paths relative to backend/model/)
BASE = os.path.join(os.path.dirname(__file__), "..", "model")
MODEL_DIR = os.path.abspath(BASE)
SCALER_PATH = os.path.join(MODEL_DIR, "scaler.joblib")
MODEL_PATH = os.path.join(MODEL_DIR, "career_rf.joblib")
CLASSES_PATH = os.path.join(MODEL_DIR, "career_classes.joblib")

scaler = joblib.load(SCALER_PATH)
rf = joblib.load(MODEL_PATH)
career_classes = joblib.load(CLASSES_PATH)

def predict_top_k(feature_vector, interest_vector, k=5, alpha=1.0):
    """
    feature_vector: numpy array (1, n_features) raw (unscaled)
    interest_vector: numpy array (n_classes,) with 0..1 values
    alpha: float influence of interests
    Returns: list of dicts: {career, model_probability, interest_score, final_score}
    """
    # scale features (scaler expects shape (n, n_features))
    Xs = scaler.transform(feature_vector)
    # model probabilities
    if hasattr(rf, "predict_proba"):
        proba = rf.predict_proba(Xs)  # shape (1, n_classes)
        proba = np.asarray(proba).flatten()
    else:
        # fallback to one-hot
        pred = rf.predict(Xs)[0]
        proba = np.zeros(len(career_classes))
        proba[pred] = 1.0

    I = interest_vector if interest_vector is not None else np.zeros_like(proba)
    alpha = float(alpha or 1.0)
    final_raw = proba * (1.0 + alpha * I)

    # normalize final scores to sum to 1, but also keep numeric
    if final_raw.sum() > 0:
        final = final_raw / final_raw.sum()
    else:
        final = final_raw

    results = []
    for idx, career in enumerate(career_classes):
        results.append({
            "career": career,
            "model_probability": float(proba[idx]),
            "interest_score": float(I[idx]),
            "final_score": float(final[idx])
        })
    results_sorted = sorted(results, key=lambda x: x["final_score"], reverse=True)[:k]
    return results_sorted
