from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

model = joblib.load('model.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():

    age = int(request.form['age'])
    income = float(request.form['income'])
    loan_amount = float(request.form['loan_amount'])
    credit_history = int(request.form['credit_history'])

    features = np.array(
        [[age, income, loan_amount, credit_history]]
    )

    prediction = model.predict(features)[0]

    if prediction == 1:
        result = "✅ Good Credit Risk (Loan Approved)"
    else:
        result = "❌ Bad Credit Risk (Loan Rejected)"

    return render_template(
        'index.html',
        prediction_text=result
    )

if __name__ == "__main__":
    app.run(debug=True)
app = Flask(__name__)

model = joblib.load('model.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():

    age = int(request.form['age'])
    income = float(request.form['income'])
    loan_amount = float(request.form['loan_amount'])
    credit_history = int(request.form['credit_history'])

    features = np.array(
        [[age, income, loan_amount, credit_history]]
    )

    prediction = model.predict(features)[0]

    if prediction == 1:
        result = "✅ Good Credit Risk (Loan Approved)"
    else:
        result = "❌ Bad Credit Risk (Loan Rejected)"

    return render_template(
        'index.html',
        prediction_text=result
    )

if __name__ == "__main__":
    app.run(debug=True)