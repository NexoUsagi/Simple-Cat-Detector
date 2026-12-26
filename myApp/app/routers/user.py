from fastapi.responses import JSONResponse
from fastapi import Depends, APIRouter

from app.services.user import get_profile, greet, add_user, delete_user
from app.dependencies.user import get_public_biodatas
from app.schemas.user import SignUp, LogIn

router = APIRouter(
    tags=["User-Interaction"]
)

@router.get("/get-users")
def get_user_profile(user_info: dict=Depends(get_public_biodatas)):
    return JSONResponse(
        status_code=200,
        content={
            "users": user_info
        }
    )

@router.post("/log-in")
def log_in(payload: LogIn):
    account = get_profile(payload)
    if account:
        return JSONResponse(
            status_code=200,
            content={
                "account": account
            }
        )

    return JSONResponse(
        status_code=401,
        content={
            "message": "Wrong password or username"
        }
    )

@router.post("/sign-up")
def sign_up(payload: SignUp):
    created = add_user(payload)

    if not created:
        return JSONResponse(
            status_code=422,
            content={
                "message": "Username already taken"
            }
        )

    return JSONResponse(
        status_code=201,
        content={
            "message": f"Welcome {payload.username}!"
        }
    )

@router.delete("/delete-account")
def delete_account(payload: LogIn):
    logged = log_in(payload)

    if logged.status_code == 401:
        return logged

    deleted = delete_user(payload)

    if not deleted:
        return JSONResponse(
            status_code=500,
            content={
                "message": "Unexpected internal server error occured"
            }
        )

    return JSONResponse(
        status_code=200,
        content={
            "message": "Account deleted"
        }
    )

@router.get("/greet")
def greet_user(longName: str, nickname: str):
    greeting = greet(longName, nickname)

    return JSONResponse(
        status_code=200,
        content=greeting["greet"]
    )