from pathlib import Path

import psycopg
from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from app.database import connect
from app.errors import AppError
from app.features.accounts.routes import router as accounts
from app.features.allocations.routes import router as allocations
from app.features.offers.routes import router as offers
from app.features.requests.routes import router as requests
from app.features.reviews.routes import router as reviews

app = FastAPI(title="Surplus Food Coordination")

for router in (accounts, offers, requests, reviews, allocations):
    app.include_router(router, prefix="/api")


@app.exception_handler(RequestValidationError)
def invalid_input(_: Request, error: RequestValidationError):
    # FastAPI's default validation response includes submitted values, including passwords.
    return JSONResponse({"detail": "اطلاعات واردشده معتبر نیست."}, 422)


@app.exception_handler(AppError)
def app_error(_: Request, error: AppError):
    return JSONResponse({"detail": str(error)}, error.status)


@app.exception_handler(NotImplementedError)
def not_implemented(_: Request, error: NotImplementedError):
    return JSONResponse({"detail": f"این بخش هنوز آماده نیست: {error}"}, 501)


@app.get("/api/health")
def health(response: Response):
    response.headers["Cache-Control"] = "no-store"
    try:
        with connect() as connection:
            connection.execute("SELECT id FROM allocations LIMIT 0")
    except psycopg.Error as error:
        raise HTTPException(503, "Database unavailable", headers={"Cache-Control": "no-store"}) from error
    return {"status": "ready"}


web = Path(__file__).resolve().parents[2] / "web" / "out"
if web.is_dir():
    app.mount("/", StaticFiles(directory=web, html=True))
