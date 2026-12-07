import streamlit as st
import pickle
import pandas as pd

model = pickle.load(open('churn_model.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))
columns = pickle.load(open('columns.pkl', 'rb'))

st.title("Customer Churn Prediction 📱")
st.write("Customer will go or stay? Check karo!")

tenure = st.slider("Tenure (Months)", 0, 72, 12)
monthly = st.number_input("Monthly Charges", 0, 200, 70)
total = st.number_input("Total Charges", 0, 10000, 1000)
contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
payment = st.selectbox("Payment Method", ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"])

if st.button("Predict"):
    # Create 1 empty row
    data = {col: 0 for col in columns}
    data['tenure'] = tenure
    data['MonthlyCharges'] = monthly
    data['TotalCharges'] = total

    # whichever user select make it 1
    for col in columns:
        if contract in col or internet in col or payment in col:
            data[col] = 1

    df_input = pd.DataFrame([data])
    df_input = df_input[columns]
    df_scaled = scaler.transform(df_input)

    pred = model.predict(df_scaled)[0]
    prob = model.predict_proba(df_scaled)[0][1]

    if pred == 1:
        st.error(f"⚠️ Customer will CHURN! Chance: {prob*100:.1f}%")
    else:
        st.success(f"✅ Customer Stay! Churn Chance: {prob*100:.1f}%")