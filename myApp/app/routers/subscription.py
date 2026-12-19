from fastapi import Header, Request, APIRouter, Depends
from fastapi.responses import JSONResponse

from app.core.ip_management import get_client_ip
from app.core.exceptions import IdempotencyError
from app.services import subscription
from app.dependencies.rate_limiter import RateLimiter
from app.core.config import RATE_LIMIT_MAX, RATE_LIMIT_WIN_SEC

router = APIRouter(
    tags=["Subscription"]
)

rate_limiter = RateLimiter(RATE_LIMIT_WIN_SEC, RATE_LIMIT_MAX)

@router.post("/subscribe", dependencies=[Depends(rate_limiter)])
def subscribe(request: Request, idempotency_key: str = Header(None, alias="Idempotency-key")):
    client_ip = get_client_ip(request)

    if not idempotency_key:
        IdempotencyError(client_ip)

    response = subscription.subscribe(idempotency_key)

    return JSONResponse(
        status_code=response["status_code"],
        content=response["content"]
    )

    