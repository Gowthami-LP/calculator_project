from fastapi import FastAPI
from pydantic import BaseModel

from calculator import multiply

app = FastAPI(title="Backend Application 3")


class Calculation(BaseModel):
    a: int | float
    b: int | float


@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "service": "app3",
        "status": "healthy",
    }


@app.post("/multiply")
def multiplication(data: Calculation) -> dict[str, str | int | float]:
    result = multiply(data.a, data.b)
    return {
        "service": "app3",
        "result": result,
    }
