from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.core.config import TEMPLATES_PATH

router = APIRouter(
    tags=["Pages"]
    )

templates = Jinja2Templates(directory=str(TEMPLATES_PATH))

@router.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )

@router.get("/catdetect", response_class=HTMLResponse)
def catdetect(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="catdetect.html"
    )

@router.get("/info", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="info.html"
    )