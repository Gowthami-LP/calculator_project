from fastapi import FastAPI
from pydantic import BaseModel

from calculator import add

app = FastAPI(title="Backend Application 1")


class Calculation(BaseModel):
    a: int | float
    b: int | float


@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "service": "app1",
        "status": "healthy",
    }


@app.post("/add")
def addition(data: Calculation) -> dict[str, str | int | float]:
    result = add(data.a, data.b)
    return {
        "service": "app1",
        "result": result,
    }
