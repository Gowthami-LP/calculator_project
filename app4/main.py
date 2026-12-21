from fastapi import FastAPI
from pydantic import BaseModel

from calculator import add, sub

app = FastAPI(title="Backend Application 4")


class Calculation(BaseModel):
    a: int
    b: int


@app.get("/health")
def health_check():
    return {
        "service": "app4",
        "status": "healthy"
    }


@app.post("/calculate")
def calculate(data: Calculation):

    return {
        "service": "app4",
        "addition": add(data.a, data.b),
        "subtraction": sub(data.a, data.b)
    }