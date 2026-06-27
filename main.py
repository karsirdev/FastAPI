from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def root():
    return {"message": "SavingsBook API"}

@app.get("/savingsbook/{savings_id}")
def get_saving(savings_id: int):
    return {"savings_id": savings_id, "name": "Sổ tiết kiệm 1"}

@app.get("/savings")
def get_savings(limit: int = 10, skip: int = 0):
    return {"limit": limit, "skip": skip}

class SavingsBook(BaseModel):
    name: str
    balance: float
    is_active: bool = True

@app.post("/savings")
def create_savings(saving: SavingsBook):
    return saving