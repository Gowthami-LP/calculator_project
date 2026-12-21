from fastapi import FastAPI
from pydantic import BaseModel

from calculator import add

app = FastAPI(title="Backend Application 1")


# Request payload structure
class Calculation(BaseModel):
    a: int
    b: int


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "service": "app1",
        "status": "healthy"
    }


# Addition endpoint
@app.post("/add")
def addition(data: Calculation):

    result = add(data.a, data.b)

    return {
        "service": "app1",
        "result": result
    }