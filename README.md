# Dynamic pricing prediction API with Flask and scikit-learn

This Python example shows how to serve a linear regression prediction over HTTP. At startup, the application fits a model to five synthetic pricing records embedded in [api.py](api.py). Each record contains a numeric product ID, a user-history value and a price. The dataset is small enough to inspect alongside the endpoint.

## Run locally

Use Python 3.12 and a virtual environment. From the repository root:

```sh
python -m pip install -r requirements.txt
python -m flask --app api run
```

Open [the example prediction](http://127.0.0.1:5000/api/dynamic_price?product_id=3&user_history=8) in a browser. The route takes two integers, `product_id` and `user_history`. Its response for this example is:

```json
{"message":"Predicted dynamic price for Product 3: $30.89"}
```

## Interpretation

The fitted value can differ from the price of an individual training row. The model treats product IDs as numbers and estimates a linear relationship. This makes the example useful for tracing inference from request to response. Its five artificial observations cannot establish demand elasticity, forecast accuracy or a production pricing policy.

[Engineering portfolio](https://github.com/Unpapamericano/engineering-portfolio)
