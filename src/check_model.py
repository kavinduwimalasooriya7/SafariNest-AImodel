import joblib

model = joblib.load("../models/wildlife_model.pkl")
encoder = joblib.load("../models/encoder.pkl")
print(type(model))
print(type(encoder))