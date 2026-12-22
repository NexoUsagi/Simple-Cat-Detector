import logging
from logging.handlers import RotatingFileHandler
import contextvars

from app.core.config import APP_LOGGING_CENTER_PATH

request_id_ctx = contextvars.ContextVar(
        "request_id", default="no-id"
    )

client_ip_ctx = contextvars.ContextVar(
    "client_ip", default="unknown"
)

class ReqIDFilter(logging.Filter):
    def filter(self, record: logging.LogRecord):
        record.request_id = request_id_ctx.get()

        return True
    
class ClientIPFilter(logging.Filter):
    def filter(self, record: logging.LogRecord):
        record.client_ip = client_ip_ctx.get()

        return True

def run_basic_conf():
    root = logging.getLogger()
    root.setLevel(logging.DEBUG)

    console = logging.StreamHandler()
    console.setLevel(logging.DEBUG)

    file = RotatingFileHandler(APP_LOGGING_CENTER_PATH, maxBytes=1000000, backupCount=3)
    file.setLevel(logging.WARNING)

    long_fmt = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | req=%(request_id)s | ip=%(client_ip)s | %(message)s"
        )
    short_fmt = logging.Formatter("%(levelname)s - %(message)s")

    console.setFormatter(short_fmt)
    file.setFormatter(long_fmt)

    file.addFilter(ReqIDFilter())
    file.addFilter(ClientIPFilter())

    root.addHandler(console)
    root.addHandler(file)