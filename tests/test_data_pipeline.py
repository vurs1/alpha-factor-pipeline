import numpy as np
import pandas as pd
import pytest

from src.data_pipeline import compute_momentum, compute_size, make_factor_matrix


def make_prices() -> pd.DataFrame:
    index = pd.date_range("2024-01-01", periods=30, freq="B")
    return pd.DataFrame(
        {
            "AAA": np.linspace(100, 130, len(index)),
            "BBB": np.linspace(100, 90, len(index)),
        },
        index=index,
    )


def test_momentum_matches_trailing_total_return():
    prices = make_prices()

    momentum = compute_momentum(prices, window=5)

    expected = prices.iloc[-1] / prices.iloc[-6] - 1
    pd.testing.assert_series_equal(momentum.iloc[-1], expected, check_names=False)


def test_factor_matrix_uses_flat_named_columns():
    factors = make_factor_matrix(make_prices(), momentum_window=5, volatility_window=5)

    assert set(factors.columns) == {
        "AAA__momentum",
        "BBB__momentum",
        "AAA__volatility",
        "BBB__volatility",
    }


def test_size_rejects_nonpositive_market_caps():
    market_caps = pd.DataFrame({"AAA": [100, 0]})

    with pytest.raises(ValueError, match="must be positive"):
        compute_size(market_caps)
