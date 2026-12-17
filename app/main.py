import pickle
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from app.schemas import HouseFeatures

app = FastAPI(title="House Price API")

MODEL_PATH = Path(__file__).parent / "model.pkl"
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)


@app.get("/")
def home():
    return FileResponse(Path(__file__).parent / "static" / "index.html")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(features: HouseFeatures):
    row = [[
        features.med_inc,
        features.house_age,
        features.ave_rooms,
        features.ave_bedrms,
        features.population,
        features.ave_occup,
        features.latitude,
        features.longitude,
    ]]
    price = float(model.predict(row)[0]) * 100000
    return {"predicted_price": round(price, 2)}
