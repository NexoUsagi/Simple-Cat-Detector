from fastapi import FastAPI, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import asyncio

from app.core.exceptions import (
    IdempotencyError,
    InputInspectionError,
    RateLimitExceededError,
    rate_limit_exceeded_error_handler,
    input_inspection_error_handler,
    idempotency_error_handler,
    global_exception_handler,
    global_http_exception_handler
    )
from app.routers import endpoints, to_ml, subscription, user
from app.core.middleware.loggings import logging_middleware
from app.dependencies.ml_model import get_model
from app.core.config import STATIC_PATH
from app.core.logging_config import run_basic_conf

run_basic_conf()

to_ml_rate_limiter = to_ml.rate_limiter
subscription_rate_limiter = subscription.rate_limiter

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.model = get_model()
    ml_rate_limiter_task = asyncio.create_task(to_ml_rate_limiter.sweep_loop())
    subscription_rate_limiter_task = asyncio.create_task(subscription_rate_limiter.sweep_loop())
    
    yield

    ml_rate_limiter_task.cancel()
    subscription_rate_limiter_task.cancel()

    app.state.model = None

app = FastAPI(
    title="IS-IT-CAT!?", 
    version="0.1.0", 
    lifespan=lifespan
    )

app.include_router(endpoints.router)
app.include_router(to_ml.router)
app.include_router(subscription.router)
app.include_router(user.router)

app.mount('/static', StaticFiles(directory=str(STATIC_PATH)), name="static")

app.add_middleware(BaseHTTPMiddleware, logging_middleware)

app.add_exception_handler(IdempotencyError, idempotency_error_handler)
app.add_exception_handler(InputInspectionError, input_inspection_error_handler)
app.add_exception_handler(RateLimitExceededError, rate_limit_exceeded_error_handler)
app.add_exception_handler(Exception, global_exception_handler)
app.add_exception_handler(HTTPException, global_http_exception_handler)

@app.get("/health")
def health_check():
    return {"status": "ok"}
