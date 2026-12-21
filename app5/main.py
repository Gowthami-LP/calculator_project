from fastapi import FastAPI
from pydantic import BaseModel

from calculator import add, sub, multiply

app = FastAPI(title="Backend Application 5")


class Calculation(BaseModel):
    a: int
    b: int


@app.get("/health")
def health_check():
    return {
        "service": "app5",
        "status": "healthy"
    }


@app.post("/calculate")
def calculate(data: Calculation):

    return {
        "service": "app5",
        "addition": add(data.a, data.b),
        "subtraction": sub(data.a, data.b),
        "multiplication": multiply(data.a, data.b)
    }