import argparse
import pickle

import numpy as np
from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

DEFAULT_INPUT = [[6.5, 30, 5.5, 1.1, 1200, 2.5, 37.87, -122.27]]


def train(model_name):
    data = fetch_california_housing()
    X, y = data.data, data.target
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    if model_name == "gradient-boosting":
        model = GradientBoostingRegressor(random_state=42)
    else:
        model = RandomForestRegressor(
            n_estimators=100, max_depth=16, min_samples_leaf=5,
            random_state=42, n_jobs=-1,
        )

    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    r2 = r2_score(y_test, pred)
    rmse = np.sqrt(mean_squared_error(y_test, pred))
    price = model.predict(DEFAULT_INPUT)[0] * 100000

    print(f"Model: {model_name}")
    print(f"R2: {r2:.4f}")
    print(f"RMSE: {rmse:.4f} (in $100,000s)")
    print(f"Default Berkeley prediction: ${price:,.2f}")

    with open("app/model.pkl", "wb") as f:
        pickle.dump(model, f)
    print("Saved app/model.pkl")
    return r2, rmse, price


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--model",
        choices=["random-forest", "gradient-boosting"],
        default="random-forest",
        help="Which model to train (default: random-forest, the v1 model)",
    )
    args = parser.parse_args()
    train(args.model)
