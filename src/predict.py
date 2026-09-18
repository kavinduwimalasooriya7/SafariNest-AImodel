import joblib
import pandas as pd

#load the model and encoder
model = joblib.load(
    "../models/wildlife_model.pkl"
)
encoder = joblib.load(
    "../models/encoder.pkl"
)
#getting user input for prediction
animal = input("Enter animal: ")
time_of_day = input("Enter time of day (Dawn, Midday, Afternoon): ")
weather = input("Enter weather (Sunny, Overcast, Rainy): ")
season = input("Enter season (Dry, Wet): ")

#creating a sample input record for prediction
sample = pd.DataFrame([
    {
        "animal": animal,
        "time_of_day": time_of_day,
        "weather": weather,
        "season": season
    }
])

#encoding the input record
sample_encoded = encoder.transform(
    sample
    )
#prediction using the trained model
prediction = model.predict(
    sample_encoded
    )

#to show the confidence of the prediction
probabilities = model.predict_proba(sample_encoded)

print()
print(f"Predicted zone for {animal} at {time_of_day} during {weather} in {season} season is: {prediction[0]}")

print ("\nPrediction confidence:")
for zone,prob in zip(model.classes_, probabilities[0]):
    print(f"{zone}: {prob:.2%}")