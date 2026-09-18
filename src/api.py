from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
import os

# Initialize FastAPI app
app = FastAPI(title="SafariNest AI Prediction API")

# Get the absolute path to the models directory to avoid path errors
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "wildlife_model.pkl")
ENCODER_PATH = os.path.join(BASE_DIR, "models", "encoder.pkl")

# Load the model and encoder ONCE when the server starts
print("Loading model and encoder...")
model = joblib.load(MODEL_PATH)
encoder = joblib.load(ENCODER_PATH)
print("Model loaded successfully!")

# Define the expected input data structure (This is like a form validation)
class PredictionInput(BaseModel):
    animal: str
    time_of_day: str
    weather: str
    season: str

# Define the main prediction endpoint
@app.post("/predict")
def predict_zone(data: PredictionInput):
    # 1. Create the DataFrame from the incoming JSON data
    sample = pd.DataFrame([
        {
            "animal": data.animal,
            "time_of_day": data.time_of_day,
            "weather": data.weather,
            "season": data.season
        }
    ])

    # 2. Encode the input
    sample_encoded = encoder.transform(sample)

    # 3. Make the prediction
    prediction = model.predict(sample_encoded)
    
    # 4. Get the probabilities (confidence)
    probabilities = model.predict_proba(sample_encoded)
    
    # Format the probabilities into a dictionary (e.g., {"Z1": 0.85, "Z2": 0.10})
    confidence_scores = {
        zone: round(float(prob), 4) 
        for zone, prob in zip(model.classes_, probabilities[0])
    }

    # 5. Return the result as JSON
    return {
        "status": "success",
        "predicted_zone": prediction[0],
        "confidence": confidence_scores
    }

# A simple health check route to make sure the server is running
@app.get("/")
def read_root():
    return {"message": "SafariNest AI API is running!"}