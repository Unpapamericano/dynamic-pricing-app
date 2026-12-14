from flask import Flask, jsonify, request
import pandas as pd
from sklearn.linear_model import LinearRegression

app = Flask(__name__)
FEATURES = ["product_id", "user_history"]


def train_dynamic_pricing_model():
    records = pd.DataFrame({
        "product_id": [1, 2, 3, 4, 5],
        "price": [20, 30, 25, 40, 35],
        "user_history": [10, 5, 8, 12, 15],
    })
    return LinearRegression().fit(records[FEATURES], records["price"])


dynamic_pricing_model = train_dynamic_pricing_model()


@app.get("/api/dynamic_price")
def dynamic_price():
    values = {}
    for feature in FEATURES:
        raw = request.args.getlist(feature)
        if len(raw) != 1:
            return jsonify(error=f"Supply one integer for {feature}."), 400
        try:
            value = int(raw[0])
        except ValueError:
            return jsonify(error=f"Supply one integer for {feature}."), 400
        if abs(value) > 2**53 - 1:
            return jsonify(error=f"{feature} exceeds the supported integer range."), 400
        values[feature] = value

    inputs = pd.DataFrame([values], columns=FEATURES)
    predicted_price = dynamic_pricing_model.predict(inputs)[0]
    return jsonify(message=f"Predicted dynamic price for Product {values['product_id']}: ${predicted_price:.2f}")


if __name__ == "__main__":
    app.run()
