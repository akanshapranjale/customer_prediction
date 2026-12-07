# Customer Churn Prediction

A Machine Learning project that predicts whether a telecom customer will churn (leave the service) or not.

A telecom company loses money when a customer leaves. If the company can predict in advance which customer is likely to leave, it can offer discounts, better plans or support to retain that customer. This project solves that business problem.

## Dataset
- IBM Telco Customer Churn Dataset
- 7043 customers, 21 columns
- Target column: `Churn` (Yes / No)

## Data Cleaning
- Checked shape, data types and missing values using Pandas
- Converted `TotalCharges` to numeric format
- Handled invalid values using `errors='coerce'` and `dropna()`
- Used One-Hot Encoding for categorical features
- Used StandardScaler for numerical features, fitted only on training data to avoid data leakage

## Models Compared

| Model | Accuracy | Churn Precision | Churn Recall | Churn F1-Score |
| :--- | :--- | :--- | :--- | :--- |
| Balanced Logistic Regression | 72.64% | 0.49 | 0.80 | 0.61 |
| Random Forest | 78.96% | 0.63 | 0.52 | 0.57 |

### Detailed Results

**1. Balanced Logistic Regression**
- Accuracy: 0.7263
- Confusion Matrix: [[724, 309], [76, 298]]
- Churn Class (1): Precision 0.49, Recall 0.80, F1 0.61

**2. Random Forest**
- Accuracy: 0.7896
- Confusion Matrix: [[917, 116], [180, 194]]
- Churn Class (1): Precision 0.63, Recall 0.52, F1 0.57

## Model Selection
Random Forest has higher overall accuracy (78.96%), but its Churn Recall is only 52%, which means it misses 180 out of 374 churning customers.

Balanced Logistic Regression has 80% Churn Recall, which means it catches 298 out of 374 churning customers. In churn prediction, missing a churning customer is more expensive for business than a false alarm.

Therefore, **Balanced Logistic Regression is the better candidate for churn detection** based on recall.

## Important Features
Contract Type, Tenure and Monthly Charges were found to be important factors for churn.

## Web App
Streamlit app built for live prediction. User enters customer details and gets Churn / No Churn result with probability.

**Note:** Current version of app takes 6 main inputs, remaining features are set to default values. This is a known limitation and will be improved by adding all customer fields.

## Tech Stack
Python, pandas, numpy, scikit-learn, Streamlit

## Project Structure
customer_prediction/
├── Customer_Churn.ipynb
├── Customer_Churn_dataset.csv
├── app.py
├── churn_model.pkl
├── scaler.pkl
├── columns.pkl
├── requirements.txt
└── README.md


## How to Run Locally
```bash
pip install -r requirements.txt
python -m streamlit run app.py

## Screenshots
# Model result
<img width="1917" height="1137" alt="result_ss" src="https://github.com/user-attachments/assets/c11c7911-786b-421d-8ef9-de89ad76d2fe" />
# App result
<img width="1917" height="1103" alt="app_ss" src="https://github.com/user-attachments/assets/45e96c4d-5c19-48ec-937f-209eb4d199c0" />

🚀 Live Demo: https://customerprediction-bes26qcfgrt6zvrljptfgr.streamlit.app/
