import time
from collections import defaultdict

idempotencies = defaultdict(defaultdict)

def subscribe(idempotency: str):
    if idempotency in idempotencies.keys():
        key = idempotencies[idempotency]

        print(
            f"[Idempotency-Clash] Key {idempotency} already used"
        )

        return {
            "status_code": key["status_code"],
            "content": key["content"]
        }

    status_code = 200
    content = "Subscribe success!"

    idempotencies[idempotency] = {
        "status_code": status_code,
        "content": content,
        "timestamp": time.time()
    }

    return {
        "status_code": status_code,
        "content": content
    }