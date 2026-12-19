from fastapi.responses import JSONResponse
from fastapi import Depends, APIRouter

from app.services.user import get_profile, greet
from app.dependencies.user import get_user

router = APIRouter(
    tags=["User-Interaction"]
)

@router.get("/profile")
def get_user_profile(user_info: dict=Depends(get_user)):
    user_profile = get_profile(user_info)

    return JSONResponse(
        status_code=user_profile["status_code"],
        content=user_profile["content"]
    )

@router.get("/greet")
def greet_user(longName: str, nickname: str):
    greeting = greet(longName, nickname)

    return JSONResponse(
        status_code=200,
        content=greeting["greet"]
    )