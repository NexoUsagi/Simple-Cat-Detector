import logging
from logging.handlers import RotatingFileHandler

from app.core.config import APP_LOGGING_CENTER_PATH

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

    root.addHandler(console)
    root.addHandler(file)