"""Walk-forward model evaluation for factor-return forecasting."""

from dataclasses import dataclass

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import TimeSeriesSplit


@dataclass(frozen=True)
class ModelResult:
    """A fitted model and its out-of-sample fold statistics."""

    model: RandomForestRegressor
    fold_metrics: pd.DataFrame


def train_model(
    features: pd.DataFrame,
    target: pd.Series,
    n_splits: int = 5,
    n_estimators: int = 200,
) -> ModelResult:
    """Evaluate a random forest with expanding-window cross-validation."""
    aligned_features, aligned_target = features.align(target, axis=0, join="inner")
    valid_rows = aligned_features.notna().all(axis=1) & aligned_target.notna()
    aligned_features = aligned_features.loc[valid_rows]
    aligned_target = aligned_target.loc[valid_rows]

    if len(aligned_features) <= n_splits:
        raise ValueError("Not enough observations for the requested cross-validation splits")

    splitter = TimeSeriesSplit(n_splits=n_splits)
    fold_rows = []
    for fold, (train_index, test_index) in enumerate(splitter.split(aligned_features), start=1):
        model = RandomForestRegressor(
            n_estimators=n_estimators,
            min_samples_leaf=5,
            random_state=42,
            n_jobs=-1,
        )
        model.fit(aligned_features.iloc[train_index], aligned_target.iloc[train_index])
        predictions = model.predict(aligned_features.iloc[test_index])
        rmse = mean_squared_error(aligned_target.iloc[test_index], predictions) ** 0.5
        fold_rows.append(
            {
                "fold": fold,
                "train_observations": len(train_index),
                "test_observations": len(test_index),
                "rmse": rmse,
            }
        )

    final_model = RandomForestRegressor(
        n_estimators=n_estimators,
        min_samples_leaf=5,
        random_state=42,
        n_jobs=-1,
    )
    final_model.fit(aligned_features, aligned_target)
    return ModelResult(final_model, pd.DataFrame(fold_rows).set_index("fold"))
