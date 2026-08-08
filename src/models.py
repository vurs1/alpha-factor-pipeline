"""Simple ML model training/evaluation skeleton for factor predictive models."""

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import TimeSeriesSplit
from sklearn.metrics import mean_squared_error


def train_model(X: pd.DataFrame, y: pd.Series):
    tscv = TimeSeriesSplit(n_splits=3)
    best_model = None
    for train_index, test_index in tscv.split(X):
        X_train, X_test = X.iloc[train_index], X.iloc[test_index]
        y_train, y_test = y.iloc[train_index], y.iloc[test_index]
        model = RandomForestRegressor(n_estimators=50, random_state=42)
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        print('fold rmse', mean_squared_error(y_test, preds, squared=False))
        best_model = model
    return best_model


if __name__ == "__main__":
    print("models module loaded")
