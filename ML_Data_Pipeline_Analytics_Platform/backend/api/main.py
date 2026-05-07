from fastapi import FastAPI
from pydantic import BaseModel
from pathlib import Path
import pandas as pd
import joblib

app = FastAPI(title="ML Data Pipeline Analytics Platform")

DATA_PATH = Path("data/processed_events.csv")
MODEL_PATH = Path("backend/ml/conversion_model.pkl")

class PredictionRequest(BaseModel):
    session_duration: float
    pages_viewed: int
    cart_value: float
    previous_purchases: int

@app.get("/")
def health_check():
    return {
        "status": "running",
        "project": "Full-Stack ML Data Pipeline and Analytics Platform"
    }

@app.get("/metrics")
def get_metrics():
    if not DATA_PATH.exists():
        return {"error": "Processed data not found. Run ETL pipeline first."}

    df = pd.read_csv(DATA_PATH)

    return {
        "total_events": int(len(df)),
        "unique_users": int(df["user_id"].nunique()),
        "conversion_rate": round(float(df["converted"].mean() * 100), 2),
        "average_session_duration": round(float(df["session_duration"].mean()), 2),
        "average_cart_value": round(float(df["cart_value"].mean()), 2)
    }

@app.get("/events")
def get_events(limit: int = 10):
    if not DATA_PATH.exists():
        return {"error": "Processed data not found. Run ETL pipeline first."}

    df = pd.read_csv(DATA_PATH)
    return df.head(limit).to_dict(orient="records")

@app.post("/predict")
def predict_conversion(req: PredictionRequest):
    if not MODEL_PATH.exists():
        return {"error": "Model not found. Train model first."}

    model = joblib.load(MODEL_PATH)

    features = [[
        req.session_duration,
        req.pages_viewed,
        req.cart_value,
        req.previous_purchases
    ]]

    probability = model.predict_proba(features)[0][1]

    return {
        "conversion_probability": round(float(probability), 4),
        "prediction": "Likely to Convert" if probability >= 0.5 else "Unlikely to Convert"
    }
