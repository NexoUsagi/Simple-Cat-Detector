from fastapi import Request
import joblib

from app.core.config import CAT_ESTIMATOR_PATH

def load_model(request: Request):
    return joblib.load(CAT_ESTIMATOR_PATH)