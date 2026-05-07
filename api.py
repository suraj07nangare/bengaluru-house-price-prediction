from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
from pathlib import Path

app = FastAPI()

# Robust path resolution
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "RidgeModel.pkl"

# Load ONLY the model. The Pipeline handles encoding automatically.
model = joblib.load(MODEL_PATH)


class HouseData(BaseModel):
    location: str
    total_sqft: float
    bath: int
    bhk: int


@app.post("/predict")
def predict(data: HouseData):
    try:
        # Convert Pydantic model directly to a DataFrame using .dict() for Pydantic v1
        df = pd.DataFrame([data.dict()])

        # Pass the RAW data to the pipeline.
        # The internal ColumnTransformer will One-Hot Encode the 'location' automatically.
        prediction = model.predict(df)[0]

        # Prevent negative predictions in edge cases
        final_price = max(0.0, float(prediction))

        return {"prediction": final_price}

    except Exception as e:
        return {"error": f"Prediction failed: {str(e)}"}