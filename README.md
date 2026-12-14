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

## Validate the inference contract

Run `python -m unittest -v` in the same environment. The tests send requests through Flask's in-process test client and verify a known prediction, repeatability, malformed queries and an unsupported method. Invalid or repeated inputs return HTTP 400. Training and inference share the same named columns so feature order is explicit.

For a real pricing pilot, compare against a simple baseline on a chronological holdout before recommending prices. Record model and dataset versions alongside each evaluation. The included contract tests establish service behavior. They do not measure business impact or out-of-sample model quality. [Flask testing guide](https://flask.palletsprojects.com/en/stable/testing/) · [scikit-learn practices](https://scikit-learn.org/stable/common_pitfalls.html)
