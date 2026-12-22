from fastapi import Request
import time, uuid
import logging

from app.core.ip_management import get_client_ip
from app.core.logging_config import request_id_ctx, client_ip_ctx

logger = logging.getLogger(__name__)

async def logging_middleware(request: Request, call_next):
    request_id = str(uuid.uuid4())
    request.state.request_id = request_id
    client_ip = get_client_ip(request)

    req_id_token = request_id_ctx.set(request_id)
    client_ip_token = client_ip_ctx.set(client_ip)

    start_time = time.perf_counter()

    try:
        response = await call_next(request)
        elapsed_ms = (time.perf_counter() - start_time) * 1000
        response.headers["X-Request-ID"] = request_id
        response.headers["X-Process-Time-Ms"] = f"{elapsed_ms:.2f}"
    
        logger.info(
            "%s %s -> %s in %sms", request.method, request.url.path, response.status_code, elapsed_ms
        )

        return response
    
    except Exception as exc:
        elapsed_ms = (time.perf_counter() - start_time) * 1000

        logger.error(
                    "%s %s -> %s in %sms", request.method, request.url.path, type(exc).__name__, elapsed_ms,
        )
        
        raise 

    finally:
        request_id_ctx.reset(req_id_token)
        client_ip_ctx.reset(client_ip_token)