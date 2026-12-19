from fastapi import Depends

from app.core.model_loader import load_model

def get_model(model=Depends(load_model)):
    return model