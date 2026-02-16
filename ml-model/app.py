from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd

app = Flask(__name__)
CORS(app)

model = joblib.load("house_model.pkl")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        print("Received data:", data)

        input_df = pd.DataFrame([{
            "bedrooms": float(data["bedrooms"]),
            "bathrooms": float(data["bathrooms"]),
            "sqft_living": float(data["sqft_living"]),
            "sqft_lot": float(data["sqft_lot"]),
            "floors": float(data["floors"]),
            "waterfront": 0,
            "view": 0,
            "condition": float(data["condition"]),
            "grade": float(data["grade"]),
            "sqft_above": float(data["sqft_above"]),
            "sqft_basement": float(data["sqft_basement"]),
            "yr_built": float(data["yr_built"]),
            "yr_renovated": 0,
            "zipcode": str(data["zipcode"]),
            "lat": float(data["lat"]),
            "long": float(data["long"]),
            "sqft_living15": float(data["sqft_living15"]),
            "sqft_lot15": float(data["sqft_lot15"])
        }])

        prediction = model.predict(input_df)[0]

        return jsonify({
            "predicted_price": int(prediction)
        })

    except Exception as e:
        print("ERROR OCCURRED:", e)
        return jsonify({"error": str(e)}), 500


app.run(debug=True)