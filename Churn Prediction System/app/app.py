import streamlit as st
import joblib
import numpy as np
import os

# Load model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "churn_model.pkl")
model = joblib.load(MODEL_PATH)

st.title("Customer Churn Prediction System")

gender = st.selectbox("Gender", ["Male", "Female"])
senior = st.selectbox("Senior Citizen", [0, 1])
partner = st.selectbox("Partner", ["Yes", "No"])
dependents = st.selectbox("Dependents", ["Yes", "No"])

tenure = st.number_input("Tenure", min_value=0)
monthly = st.number_input("Monthly Charges", min_value=0.0)
total = st.number_input("Total Charges", min_value=0.0)

if st.button("Predict"):
    gender = 1 if gender == "Male" else 0
    partner = 1 if partner == "Yes" else 0
    dependents = 1 if dependents == "Yes" else 0

    data = np.array([[gender, senior, partner, dependents,
                      tenure, monthly, total]])

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error("❌ Customer is likely to churn.")
    else:
        st.success("✅ Customer is likely to stay.")