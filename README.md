# 📱 Customer Churn Prediction

## Business Problem
Getting a new customer is 5x more expensive than retaining an old one.
The goal of this project is to predict which telecom customer is going to leave, so the company can offer them a discount / offer in time and retain them.

## Dataset
- **Source:** Telco Customer Churn Dataset
- **Records:** 7,043 customers
- **Columns:** 21

## Data Cleaning
- Converted `TotalCharges` to numeric, invalid values converted to NaN using `errors='coerce'`.
- Dropped missing rows using `dropna()` because only 11 rows were missing (0.15%), so it does not affect the data.

## Model Comparison

| Model | Accuracy | Churn Recall | Precision | F1-Score |
| :--- | :--- | :--- | :--- | :--- |
| Balanced Logistic Regression | 73.13% | **79%** | - | - |
| Random Forest | 78.54% | 48% | - | - |

## Final Model Selection
Final model selected is **Balanced Logistic Regression**, because in Churn, **Recall** is most important. Losing a customer is more costly for the company, so we want to catch as many churning customers as possible, even if accuracy is slightly lower.

**Important Features:** Contract Type, Tenure, Monthly Charges

## Tech Stack
Python, Pandas, Scikit-learn, Streamlit

## Live Demo
[Click here to view Live App](https://customer-prediction.streamlit.app)

## How to Run
```bash
pip install -r requirements.txt
streamlit run app.py
