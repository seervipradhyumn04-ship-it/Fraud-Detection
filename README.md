# Fraud Detection System using Machine Learning

## Project Overview

This project is a Machine Learning based Fraud Detection System developed using Python, Scikit-learn, Flask, HTML, and CSS.

The system predicts whether a financial transaction is Fraudulent or Legitimate based on transaction details entered by the user.

---

## Technologies Used

- Python
- Flask
- HTML
- CSS
- Scikit-learn
- Pandas
- NumPy
- Joblib

---

## Dataset Features

- Amount
- Transaction Type
- Location
- Device Type
- Time Of Day
- Previous Fraud
- Transaction Speed

Target Variable:

- Fraud (0 = Legitimate, 1 = Fraud)

---

## Machine Learning Steps

- Data Cleaning
- Missing Value Handling
- Label Encoding
- Feature Scaling
- Train-Test Split
- Random Forest Classification
- Model Evaluation
- Model Saving using Joblib

---

## Project Structure

```
Fraud Detection
│
├── app.py
├── requirements.txt
│
├── model
│   ├── model.pkl
│   ├── scaler.pkl
│   └── encoders.pkl
│
├── static
│   └── style.css
│
├── templates
│   ├── index.html
│   └── result.html
│
└── fraud_detection.csv
```

---

## Model Accuracy

Accuracy : 88.25%

---

## How to Run

Install Dependencies

```
pip install -r requirements.txt
```

Run Flask Application

```
python app.py
```

Open Browser

```
http://127.0.0.1:5000
```

---

## Author

Priya Deshmukh

Machine Learning Project using Flask