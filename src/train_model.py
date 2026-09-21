import pandas  as pd
from sklearn.preprocessing import OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay, classification_report
import matplotlib.pyplot as plt 
import joblib

#Load the dataset
df = pd.read_csv("../data/safari_dataset.csv")
print(df.head())

#Input features
x= df[
    [
        "animal",
        "time_of_day",
        "weather",
        "season"

    ]
]
#Target feature
y = df["zone"]

#used to encode the categorical features into numerical format for model training
encoder = OneHotEncoder(
    handle_unknown="ignore"
)
x_encoded = encoder.fit_transform(x)
print("Encoded features shape:", x_encoded.shape)

# Split the dataset into training and testing sets
x_train, x_test, y_train, y_test = train_test_split( 
    x_encoded,
    y,
    test_size=0.2,
    random_state=42
)
print ("Training records:",x_train.shape[0])
print ("Testing records:",x_test.shape[0])

# Create the model 
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train the model

model.fit(
    x_train,
    y_train
)

print ("Model training completed.")

# Evaluate the model
predictions = model.predict(x_test)
print("Predictions:", predictions[:10])

#check accuracy
accuracy = accuracy_score(
    y_test,
    predictions
)
print("Model accuracy:",f"{accuracy:.2%}" )

# Create confusion matrix
cm = confusion_matrix(y_test, predictions)

# Display confusion matrix
disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=model.classes_
)

disp.plot()
plt.title("Wildlife Zone Prediction - Confusion Matrix")
plt.show()

print("\nClassification Report:")
print(classification_report(y_test, predictions))


#compare actual vs predicted values
results =pd.DataFrame(
    {
        "Actual": y_test,
        "Predicted": predictions
    }
)

print (results.head(10))

#model saving
joblib.dump(
    model,
    "../models/wildlife_model.pkl"
)

joblib.dump(
    encoder,
    "../models/encoder.pkl"
)

print("Model and encoder saved successfully!")
