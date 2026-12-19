from app.schemas import animal
from app.core.config import MODEL_DECISION_THRESHOLD
from app.core.exceptions import InputInspectionError

from sklearn.base import BaseEstimator
import pandas as pd

def predict(payload: animal.AnimalFeatures, model: BaseEstimator):
    anomalies: list[str] = []
    if payload.n_legs > 12:
        anomalies.append("extreme_legs_quantity")
    if payload.can_meowing == "yes" and payload.furry == "no":
        anomalies.append("meowing_without_fut")

    if anomalies:
        raise InputInspectionError(payload.model_dump(), anomalies)

    df_input = pd.DataFrame([payload.model_dump()])
    prob_kucing = float(model.predict_proba(df_input)[0][1])
    is_cat = prob_kucing >= MODEL_DECISION_THRESHOLD

    return {
        "is_cat": is_cat,
        "cat_probability": round(prob_kucing, 4),
        "threshold_used": MODEL_DECISION_THRESHOLD,
        "anomaly_flags": anomalies,
        "verdict": "Ini kucing! 🐱" if is_cat else "Bukan kucing."
    }