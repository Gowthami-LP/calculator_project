from fastapi import FastAPI
from pydantic import BaseModel

from calculator import add, sub

app = FastAPI(title="Backend Application 4")


class Calculation(BaseModel):
    a: int | float
    b: int | float


@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "service": "app4",
        "status": "healthy",
    }


@app.post("/calculate")
def calculate(data: Calculation) -> dict[str, str | int | float]:
    return {
        "service": "app4",
        "addition": add(data.a, data.b),
        "subtraction": sub(data.a, data.b),
    }
