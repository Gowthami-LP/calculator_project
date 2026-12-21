from fastapi import FastAPI
from pydantic import BaseModel

from calculator import sub

app = FastAPI(title="Backend Application 2")


class Calculation(BaseModel):
    a: int | float
    b: int | float


@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "service": "app2",
        "status": "healthy",
    }


@app.post("/subtract")
def subtraction(data: Calculation) -> dict[str, str | int | float]:
    result = sub(data.a, data.b)
    return {
        "service": "app2",
        "result": result,
    }
