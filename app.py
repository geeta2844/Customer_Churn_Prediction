import streamlit as st
import pandas as pd
import joblib

model = joblib.load("churn_model.pkl")
features = joblib.load("feature_names.pkl")

st.set_page_config(page_title="Customer Churn Prediction")

st.title("📉 Customer Churn Prediction System")

st.write(
    "Predict whether a customer is likely to leave the service."
)

gender = st.selectbox(
    "Gender",
    ["Female", "Male"]
)

senior = st.selectbox(
    "Senior Citizen",
    ["No", "Yes"]
)

partner = st.selectbox(
    "Partner",
    ["No", "Yes"]
)

dependents = st.selectbox(
    "Dependents",
    ["No", "Yes"]
)

tenure = st.slider(
    "Tenure Months",
    0,
    72,
    12
)

monthly_charges = st.number_input(
    "Monthly Charges",
    min_value=0.0,
    max_value=200.0,
    value=70.0
)

total_charges = st.number_input(
    "Total Charges",
    min_value=0.0,
    max_value=10000.0,
    value=1000.0
)

contract = st.selectbox(
    "Contract Type",
    ["Month-to-month", "One year", "Two year"]
)

if st.button("Predict Churn"):

    input_data = pd.DataFrame({
        "Gender": [1 if gender == "Male" else 0],
        "Senior Citizen": [1 if senior == "Yes" else 0],
        "Partner": [1 if partner == "Yes" else 0],
        "Dependents": [1 if dependents == "Yes" else 0],
        "Tenure Months": [tenure],
        "Phone Service": [1],
        "Multiple Lines": [0],
        "Internet Service": [1],
        "Online Security": [0],
        "Online Backup": [0],
        "Device Protection": [0],
        "Tech Support": [0],
        "Streaming TV": [0],
        "Streaming Movies": [0],
        "Contract": [
            0 if contract == "Month-to-month"
            else 1 if contract == "One year"
            else 2
        ],
        "Paperless Billing": [1],
        "Payment Method": [0],
        "Monthly Charges": [monthly_charges],
        "Total Charges": [total_charges],
        "Churn Score": [50],
        "CLTV": [4000]
    })

    input_data = input_data[features]

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.error(
            f"⚠️ High Churn Risk ({probability*100:.2f}%)"
        )
    else:
        st.success(
            f"✅ Low Churn Risk ({(1-probability)*100:.2f}%)"
        )

    st.metric(
        "Churn Probability",
        f"{probability*100:.2f}%"
    )