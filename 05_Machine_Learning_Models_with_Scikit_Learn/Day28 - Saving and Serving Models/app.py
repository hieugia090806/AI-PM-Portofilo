"""Optional stretch goal: serve the Day 28 model as a web API.

    pip install fastapi uvicorn
    python serving.py               # creates price_model.joblib
    uvicorn app:app --reload        # open http://127.0.0.1:8000/docs
"""
from pathlib import Path

import joblib
from fastapi import FastAPI, HTTPException

from serving import MODEL_VERSION, predict_batch, predict_one

app = FastAPI(title="HCMC apartment price API", version=MODEL_VERSION)
MODEL = joblib.load(Path(__file__).with_name("price_model.joblib"))


@app.get("/health")
def health():
    return {"status": "ok", "model_version": MODEL_VERSION}


@app.post("/predict")
def predict(listing: dict):
    try:
        return predict_one(MODEL, listing)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))


@app.post("/predict_batch")
def predict_many(listings: list[dict]):
    return predict_batch(MODEL, listings)
