from fastapi import FastAPI
from pydantic import BaseModel

from calculator import sub

app = FastAPI(title="Backend Application 2")


class Calculation(BaseModel):
    a: int
    b: int


@app.get("/health")
def health_check():
    return {
        "service": "app2",
        "status": "healthy"
    }


@app.post("/subtract")
def subtraction(data: Calculation):

    result = sub(data.a, data.b)

    return {
        "service": "app2",
        "result": result
    }