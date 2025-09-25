
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
import os

app = FastAPI(title="California Housing Model API")

MODEL_PATH = os.getenv("MODEL_PATH", "models/model.joblib")

class PredictRequest(BaseModel):
    features: list

class PredictResponse(BaseModel):
    prediction: float

artifact = joblib.load(MODEL_PATH)
model = artifact["model"]
feature_names = artifact["feature_names"]

@app.get("/health")
def health():
    return {"status": "ok", "features": feature_names}

@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest):
    X = np.array(req.features, dtype=float)
    X = X.reshape(1, -1) if X.ndim == 1 else X
    pred = float(model.predict(X)[0])
    return {"prediction": pred}
