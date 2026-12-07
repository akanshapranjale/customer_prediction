# Customer Churn Prediction

A machine learning project that predicts whether a customer will churn (leave the service) or not, based on customer behaviour and subscription details.

This project includes data cleaning, EDA, model training, hyperparameter tuning, and a Streamlit web application for live prediction.

## Demo
Run the app locally and enter customer details to get instant prediction - Churn or No Churn.

## Features Used
- Age
- Gender
- Tenure
- Usage Frequency
- Support Calls
- Payment Delay
- Subscription Type
- Contract Length
- Total Spend
- Last Interaction

## Models Explored
- Random Forest (Final Model)
- XGBoost
- Logistic Regression
- Decision Tree
- KNN, SVM, Naive Bayes

## Final Model & Results
Random Forest with Grid Search tuning.

- Accuracy: 0.94
- Precision: 0.90
- Recall: 1.00
- F1 Score: 0.95

## Web Application
Streamlit app with:
- Input form for customer details
- Live prediction
- Churn / No Churn result with probability

## Tech Stack
- Python, pandas, numpy
- matplotlib, seaborn
- scikit-learn, XGBoost
- imbalanced-learn (SMOTE)
- Streamlit

## Project Structure
