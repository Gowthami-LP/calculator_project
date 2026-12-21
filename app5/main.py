from fastapi import FastAPI
from pydantic import BaseModel

from calculator import add, multiply, sub

app = FastAPI(title="Backend Application 5")


class Calculation(BaseModel):
    a: int | float
    b: int | float


@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "service": "app5",
        "status": "healthy",
    }


@app.post("/calculate")
def calculate(data: Calculation) -> dict[str, str | int | float]:
    return {
        "service": "app5",
        "addition": add(data.a, data.b),
        "subtraction": sub(data.a, data.b),
        "multiplication": multiply(data.a, data.b),
    }
