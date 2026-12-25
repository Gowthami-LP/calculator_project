from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from pymongo.errors import PyMongoError

from calculator import multiply

from .db import close_db, get_history, ping_db, save_calculation

SERVICE_NAME = "app3"


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    yield
    close_db()


app = FastAPI(title="Backend Application 3", lifespan=lifespan)


class Calculation(BaseModel):
    a: int | float
    b: int | float


@app.get("/health")
def health_check() -> dict[str, str]:
    try:
        ping_db()
    except PyMongoError as error:
        raise HTTPException(status_code=503, detail="Database unavailable") from error
    return {
        "service": SERVICE_NAME,
        "status": "healthy",
        "database": "connected",
    }


@app.post("/multiply")
def multiplication(data: Calculation) -> dict[str, Any]:
    result = multiply(data.a, data.b)
    try:
        record_id = save_calculation(
            {
                "operation": "multiply",
                "a": data.a,
                "b": data.b,
                "result": result,
            }
        )
    except PyMongoError as error:
        raise HTTPException(
            status_code=503, detail="Unable to save or retrieve calculation data"
        ) from error
    return {
        "service": SERVICE_NAME,
        "id": record_id,
        "result": result,
    }


@app.get("/history")
def calculation_history(limit: int = Query(default=50, ge=1, le=500)) -> dict[str, Any]:
    try:
        records = get_history(limit=limit)
    except PyMongoError as error:
        raise HTTPException(
            status_code=503, detail="Unable to save or retrieve calculation data"
        ) from error
    return {
        "service": SERVICE_NAME,
        "count": len(records),
        "history": records,
    }
