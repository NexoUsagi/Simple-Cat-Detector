from pathlib import Path

ROOT_PATH = Path(__file__).resolve().parent.parent.parent

APP_PATH = ROOT_PATH / "app"
ARTIFACTS_PATH = ROOT_PATH / "artifacts"
APP_LOGGING_CENTER_PATH = APP_PATH / "logs" / "app.log"

TEMPLATES_PATH = APP_PATH / "templates"
STATIC_PATH = APP_PATH / "static"
CAT_ESTIMATOR_PATH = ARTIFACTS_PATH / "cat_estimator.joblib"

print(CAT_ESTIMATOR_PATH)

MODEL_DECISION_THRESHOLD = 0.55

RATE_LIMIT_MAX = 10
RATE_LIMIT_WIN_SEC = 60