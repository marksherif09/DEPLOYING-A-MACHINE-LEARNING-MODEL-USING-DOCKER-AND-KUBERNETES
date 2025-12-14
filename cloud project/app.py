from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title="House Price Prediction API")

# Load trained model
model = joblib.load("model.pkl")

# Input schema
class HouseData(BaseModel):
    MedInc: float
    HouseAge: float
    AveRooms: float
    AveBedrms: float
    Population: float
    AveOccup: float
    Latitude: float
    Longitude: float

@app.get("/healthz")
def health_check():
    return {"status": "ok"}

@app.post("/predict")
def predict(data: HouseData):
    features = np.array([[  
        data.MedInc,
        data.HouseAge,
        data.AveRooms,
        data.AveBedrms,
        data.Population,
        data.AveOccup,
        data.Latitude,
        data.Longitude
    ]])
    prediction = model.predict(features)
    return {"predicted_price": float(prediction[0])}
