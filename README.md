# Customer Churn Prediction

A Machine Learning project that predicts whether a telecom customer will churn or not, based on customer details, services and billing information.

## Dataset
IBM Telco Customer Churn Dataset

## Features Used
- gender, SeniorCitizen, Partner, Dependents, tenure
- PhoneService, MultipleLines, InternetService
- OnlineSecurity, OnlineBackup, DeviceProtection, TechSupport
- StreamingTV, StreamingMovies
- Contract, PaperlessBilling, PaymentMethod
- MonthlyCharges, TotalCharges

## Model Used
- Random Forest Classifier

## Web App
Streamlit app for live prediction. User enters customer details and gets Churn / No Churn result.

## Tech Stack
Python, pandas, scikit-learn, Streamlit

## Project Structure
customer_prediction/
├── Customer_Churn.ipynb
├── Customer_Churn_dataset.csv
├── app.py
├── churn_model.pkl
├── scaler.pkl
├── columns.pkl
├── requirements.txt
└── README.mdjavascript

## How to Run Locally
```bash
pip install -r requirements.txt
python -m streamlit run app.py

