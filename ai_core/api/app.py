from fastapi import FastAPI
from ai_core.advisor.advisor import get_advice

app = FastAPI(title="AgriVerse Smart Farming Simulator API")

@app.get("/")
def root():
    return {"message": "Welcome to the AgriVerse Smart Farming Simulator API"}

@app.get("/advice/{category}")
def advice(category: str):
    return get_advice(category)