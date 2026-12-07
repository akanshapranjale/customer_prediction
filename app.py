import streamlit as st
import pickle
import pandas as pd

st.set_page_config(page_title="Customer Churn Prediction", page_icon="💜", layout="centered")

st.markdown("""
<style>
.stApp { background-color: #FFFFFF; }
h1 { color: #6B46C1 !important; text-align: center; }
label, p, span { color: #1A202C !important; }
.stButton>button { background: linear-gradient(90deg, #805AD5, #D53F8C); color: white !important; border-radius: 20px; height: 50px; font-size: 18px; font-weight: bold; border: none; width: 100%; }
</style>
""", unsafe_allow_html=True)

model = pickle.load(open('churn_model.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))
columns = pickle.load(open('columns.pkl', 'rb'))

st.markdown("<h1>💜 Customer Churn Prediction</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; font-size:18px; color:grey;'>Will this customer leave us? Let's check it out!</p>", unsafe_allow_html=True)

tenure = st.slider("Tenure (Months)", 0, 72, 12)
monthly = st.number_input("Monthly Charges", 0, 200, 70)
total = st.number_input("Total Charges", 0, 10000, 1000)
contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
payment = st.selectbox("Payment Method", ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"])
senior = st.selectbox("Senior Citizen", ["No", "Yes"])
partner = st.selectbox("Partner", ["No", "Yes"])
paperless = st.selectbox("Paperless Billing", ["No", "Yes"])

if st.button("Predict"):
    data = {col: 0 for col in columns}
    data['tenure'] = tenure
    data['MonthlyCharges'] = monthly
    data['TotalCharges'] = total
    if 'SeniorCitizen' in data:
        data['SeniorCitizen'] = 1 if senior == "Yes" else 0

    # FIXED: Use exact column names, not 'in' matching
    # This prevents "No" from matching OnlineSecurity_No, etc.
    if f"Contract_{contract}" in data:
        data[f"Contract_{contract}"] = 1
    if f"InternetService_{internet}" in data:
        data[f"InternetService_{internet}"] = 1
    if f"PaymentMethod_{payment}" in data:
        data[f"PaymentMethod_{payment}"] = 1
    if f"Partner_{partner}" in data:
        data[f"Partner_{partner}"] = 1
    if f"PaperlessBilling_{paperless}" in data:
        data[f"PaperlessBilling_{paperless}"] = 1

    df_input = pd.DataFrame([data])
    df_input = df_input[columns]
    df_scaled = scaler.transform(df_input)

    pred = model.predict(df_scaled)[0]
    prob = model.predict_proba(df_scaled)[0][1]

    if pred == 1:
        st.markdown(f"<div style='background-color:#FEB2B2; padding:20px; border-radius:15px; text-align:center; color:#000000; font-size:20px; font-weight:bold;'>⚠️ Customer will CHURN! Chance: {prob*100:.1f}%</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div style='background-color:#9AE6B4; padding:20px; border-radius:15px; text-align:center; color:#000000; font-size:20px; font-weight:bold;'>✅ Customer Will Stay! Churn Chance: {prob*100:.1f}%</div>", unsafe_allow_html=True)
