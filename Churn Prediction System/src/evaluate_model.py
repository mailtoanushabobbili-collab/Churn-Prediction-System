import pandas as pd
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import joblib

# Load data
df = pd.read_csv("data/cleaned_data.csv")

X = df.drop("Churn", axis=1)
y = df["Churn"]

# Load model
model = joblib.load("models/churn_model.pkl")

# Predict
y_pred = model.predict(X)

# Results
print("Accuracy:", accuracy_score(y, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y, y_pred))
print("Report:\n", classification_report(y, y_pred))