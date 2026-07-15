# 📉 Customer Churn Prediction System

## Overview

The Customer Churn Prediction System is a Machine Learning project that predicts whether a customer is likely to leave a service based on customer demographics, subscription details, and usage patterns.

The model is trained using the Telco Customer Churn dataset and helps businesses identify customers at risk of churning so that retention strategies can be implemented.

---

## Features

- Predict customer churn risk
- Interactive Streamlit dashboard
- Machine Learning based prediction
- Probability-based churn analysis
- User-friendly interface

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
- OpenPyXL

---

## Machine Learning Algorithm

### Random Forest Classifier

Random Forest is an ensemble learning algorithm that combines multiple decision trees to improve prediction accuracy and reduce overfitting.

---

## Dataset Information

Dataset: Telco Customer Churn Dataset

Total Records: 7043

Features Used:

- Gender
- Senior Citizen
- Partner
- Dependents
- Tenure Months
- Phone Service
- Multiple Lines
- Internet Service
- Online Security
- Online Backup
- Device Protection
- Tech Support
- Streaming TV
- Streaming Movies
- Contract
- Paperless Billing
- Payment Method
- Monthly Charges
- Total Charges
- Churn Score
- CLTV

Target Variable:

- Churn Value (0 = No Churn, 1 = Churn)

---

## Model Performance

- Algorithm: Random Forest Classifier
- Accuracy: 93.4%

---

## Project Structure

```text
CUSTOMER_CHURN_PREDICTION/
│
├── Telco_customer_churn.xlsx
├── trainmodel.py
├── app.py
├── churn_model.pkl
├── feature_names.pkl
├── requirements.txt
├── README.md
└── screenshots/
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/Customer-Churn-Prediction.git
cd Customer-Churn-Prediction
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Train Model

```bash
python trainmodel.py
```

### Run Application

```bash
python -m streamlit run app.py
```

---

## How It Works

1. Load customer churn dataset.
2. Preprocess and encode categorical features.
3. Train Random Forest Classifier.
4. Save trained model using Joblib.
5. Accept customer details through Streamlit dashboard.
6. Predict churn risk and display results.

---

## Sample Output

Input:

- Gender: Male
- Tenure Months: 12
- Monthly Charges: 75

Output:

- Churn Prediction: High Risk
- Churn Probability: 82%

---

## Future Enhancements

- Advanced data visualization
- Feature importance analysis
- Customer retention recommendations
- Deployment on Streamlit Cloud
- Real-time prediction dashboard

---

## Author

Gitanjali Thavare

