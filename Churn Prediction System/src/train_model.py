import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

# Load CLEAN data ONLY
df = pd.read_csv("data/cleaned_data.csv")

# Split
X = df.drop("Churn", axis=1)
y = df["Churn"]

# Final safety check (VERY IMPORTANT)


# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save model
os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/churn_model.pkl")

print("Model trained successfully!") 