from fastapi import FastAPI
from pydantic import BaseModel

from calculator import multiply

app = FastAPI(title="Backend Application 3")


class Calculation(BaseModel):
    a: int
    b: int


@app.get("/health")
def health_check():
    return {
        "service": "app3",
        "status": "healthy"
    }


@app.post("/multiply")
def multiplication(data: Calculation):

    result = multiply(data.a, data.b)

    return {
        "service": "app3",
        "result": result
    }