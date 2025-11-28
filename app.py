
import streamlit as st
import joblib
import numpy as np

model = joblib.load("final_dummy_model.pkl")

st.title("📊 Customer Churn Prediction App (Dummy Model)")

gender = st.selectbox("Gender", ["Male", "Female"])
senior = st.selectbox("Senior Citizen", [0, 1])
tenure = st.number_input("Tenure (Months)", 0, 200)
monthly = st.number_input("Monthly Charges", 0.0)
total = st.number_input("Total Charges", 0.0)

if st.button("Predict"):
    g = 1 if gender == "Male" else 0
    data = np.array([[g, senior, tenure, monthly, total]])
    result = model.predict(data)[0]
    st.success("Customer Churn: YES" if result==1 else "Customer Churn: NO")
