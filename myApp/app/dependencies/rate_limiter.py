import logging
from fastapi import Request
from collections import defaultdict, deque
import time
import asyncio

from app.core.exceptions import RateLimitExceededError
from app.core.ip_management import get_client_ip

logger = logging.getLogger(__name__)

class RateLimiter:
    def __init__(self, win_sec: int | float, rate_max: int):
        self.win_sec = win_sec
        self.rate_max = rate_max
        self.request_history = defaultdict(deque)

    async def __call__(self, request: Request):
        client_ip = get_client_ip(request)
        request_id = getattr(request.state, "request_id", "no-id")

        now = time.monotonic()
        q = self.request_history[client_ip]

        while q and now - q[0] > self.win_sec:
            q.popleft()

        if len(q) >= self.rate_max:
            logger.warning(
                "Rate limit exceeded", 
                extra={"request_id": request_id, "client_ip": client_ip}
            )

            raise RateLimitExceededError(q[0] + self.win_sec - now)
            
        q.append(now)

    def sweep(self):
        for ip in list(self.request_history):
            now = time.monotonic()
            q = self.request_history[ip]

            while q and now - q[0] > self.win_sec:
                q.popleft()

            if not q:
                del self.request_history[ip]

    async def sweep_loop(self):
        while True:
            await asyncio.sleep(self.win_sec)
            self.sweep()