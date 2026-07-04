# Customer Churn Prediction System

## Project Overview
The Customer Churn Prediction System is a Machine Learning project that predicts whether a customer is likely to leave (churn) or stay with a company based on customer information.

## Features
- Customer data preprocessing
- Machine Learning model training
- Customer churn prediction
- Interactive Streamlit web application
- Easy-to-use user interface

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit

## Project Structure

Customer_Churn_Prediction_System/
│
├── app/
│   └── app.py
├── data/
│   ├── customer_churn.csv
│   └── cleaned_data.csv
├── models/
│   └── churn_model.pkl
├── src/
│   ├── data_preprocessing.py
│   └── train_model.py
    └── evaluate_model.py

├── requirements.txt
└── README.md

## Installation

1. Clone or download the project.

2. Install the required libraries:

pip install -r requirements.txt

3. Run the preprocessing script:

python src/data_preprocessing.py

4. Train the model:

python src/train_model.py

5. Run the Streamlit application:

streamlit run app/app.py

## Input Features
- Gender
- Senior Citizen
- Partner
- Dependents
- Tenure
- Monthly Charges
- Total Charges

## Output
The application predicts whether the customer is:
- Likely to Churn
- Likely to Stay

## Future Enhancements
- Improve prediction accuracy using advanced machine learning algorithms.
- Add data visualization dashboards.
- Deploy the application on Streamlit Cloud or Render.
- Integrate with a real-time customer database.

## Author
Anusha Bobbili