import numpy as np
import pandas as pd

from src.utils import (
    annualized_return,
    annualized_volatility,
    cumulative_returns,
    max_drawdown,
    sharpe_ratio,
)


def test_cumulative_returns_compound_daily_results():
    returns = pd.Series([0.10, -0.05])

    result = cumulative_returns(returns)

    assert np.isclose(result.iloc[-1], 0.045)


def test_performance_metrics_are_finite_for_varying_returns():
    returns = pd.Series([0.01, -0.005, 0.007, -0.002, 0.004])

    assert np.isfinite(annualized_return(returns))
    assert np.isfinite(annualized_volatility(returns))
    assert np.isfinite(sharpe_ratio(returns))


def test_max_drawdown_tracks_peak_to_trough_decline():
    returns = pd.Series([0.10, -0.20, 0.05])

    assert np.isclose(max_drawdown(returns), -0.20)
