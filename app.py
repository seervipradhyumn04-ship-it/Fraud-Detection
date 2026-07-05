from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

model = joblib.load("model/model.pkl")
scaler = joblib.load("model/scaler.pkl")
encoders = joblib.load("model/encoders.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    amount = float(request.form["Amount"])

    transactiontype = encoders["TransactionType"].transform(
        [request.form["TransactionType"]]
    )[0]

    location = encoders["Location"].transform(
        [request.form["Location"]]
    )[0]

    devicetype = encoders["DeviceType"].transform(
        [request.form["DeviceType"]]
    )[0]

    timeofday = encoders["TimeOfDay"].transform(
        [request.form["TimeOfDay"]]
    )[0]

    previousfraud = int(request.form["PreviousFraud"])

    transactionspeed = float(request.form["TransactionSpeed"])

    data = np.array([[
        amount,
        transactiontype,
        location,
        devicetype,
        timeofday,
        previousfraud,
        transactionspeed
    ]])

    data = scaler.transform(data)

    prediction = model.predict(data)

    if prediction[0] == 1:
        result = "🚨 Fraud Transaction Detected"
    else:
        result = "✅ Legitimate Transaction"

    return render_template("result.html", prediction=result)


if __name__ == "__main__":
    app.run(debug=True)