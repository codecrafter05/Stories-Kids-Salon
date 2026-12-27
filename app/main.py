from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import PlainTextResponse
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as HTTPError
from starlette.middleware.sessions import SessionMiddleware

from . import admin, site
from .config import BASE, SECRET_KEY, SITE_URL
from .db import Session

app = FastAPI(title="Stories Kids Salon", docs_url=None, redoc_url=None, openapi_url=None, redirect_slashes=False)
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")


@app.middleware("http")
async def same_site_forms(request: Request, call_next):
    """Refuse forms that another website sends to us."""
    origin = request.headers.get("origin")
    if request.method == "POST" and origin and origin.split("//")[-1] != request.headers.get("host"):
        return PlainTextResponse("Forbidden", 403)
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    return response


app.add_middleware(
    SessionMiddleware, secret_key=SECRET_KEY, max_age=60 * 60 * 12,
    same_site="lax", https_only=SITE_URL.startswith("https"),
)


@app.exception_handler(HTTPError)
async def errors(request: Request, error: HTTPException):
    if error.status_code == 303:
        return PlainTextResponse("", 303, headers=error.headers)
    if error.status_code != 404:
        return PlainTextResponse(str(error.detail), error.status_code)
    with Session() as db:
        return site.not_found(request, db)


app.include_router(admin.router)
app.include_router(site.router)
