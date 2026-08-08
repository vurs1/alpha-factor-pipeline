import numpy as np
import pandas as pd

from src.models import ModelResult, train_model


def test_train_model_reports_each_walk_forward_fold():
    rng = np.random.default_rng(42)
    features = pd.DataFrame(rng.normal(size=(60, 3)), columns=["momentum", "volatility", "size"])
    target = pd.Series(rng.normal(size=60))

    result = train_model(features, target, n_splits=3, n_estimators=10)

    assert isinstance(result, ModelResult)
    assert list(result.fold_metrics.columns) == [
        "train_observations",
        "test_observations",
        "rmse",
    ]
    assert len(result.fold_metrics) == 3
    assert np.isfinite(result.fold_metrics["rmse"]).all()
