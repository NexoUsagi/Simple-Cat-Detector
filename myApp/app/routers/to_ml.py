from fastapi import APIRouter, Depends

from app.schemas import animal
from app.services import detect_cat as Cat
from app.core.model_loader import load_model
from app.dependencies.rate_limiter import RateLimiter
from app.core.config import RATE_LIMIT_MAX, RATE_LIMIT_WIN_SEC

router = APIRouter(
    tags=["ML-Interaction"]
)

rate_limiter = RateLimiter(RATE_LIMIT_WIN_SEC, RATE_LIMIT_MAX)

@router.post("/predict", dependencies=[Depends(rate_limiter)])
def cat_predict(payload: animal.AnimalFeatures, model = Depends(load_model)):
    return Cat.predict(payload, model)