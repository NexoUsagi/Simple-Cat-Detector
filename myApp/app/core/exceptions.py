from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse

from typing import Any

class RateLimitExceededError(Exception):
    def __init__(self, retry_after: float | int):
        self.retry_after = retry_after

async def rate_limit_exceeded_error_handler(request: Request, exc: RateLimitExceededError):
    return JSONResponse(
        status_code=429,
        content={
            "message": f"Too many request, try again in {exc.retry_after:.2f}s"
        }
    )

class InputInspectionError(Exception):
    def __init__(self, from_user: Any, anomalies: list[str]):
        self.from_user = from_user
        self.anomalies = anomalies

async def input_inspection_error_handler(request: Request, exc: InputInspectionError):
    return JSONResponse(
        status_code=422,
        content={
            "message": f"Unexpected input, {exc.from_user}. With flag(s) {exc.anomalies}"
        }
    )

class IdempotencyError(Exception):
    def __init__(self, client_ip: str):
        self.client_ip = client_ip

async def idempotency_error_handler(request: Request, exc: IdempotencyError):
    return JSONResponse(
        status_code=422,
        content={
            "message": "This operation need an idempotency key"
        }
    )

async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "message": "Internal server error"
        }
    )

async def global_http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "detail": str(exc.detail)
        },
        headers=exc.headers
    )