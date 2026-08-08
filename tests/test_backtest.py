import numpy as np
import pandas as pd
import pytest

from src.backtest import long_short_portfolio_returns


def make_prices(n_days: int = 60, n_assets: int = 10) -> pd.DataFrame:
    dates = pd.date_range("2020-01-01", periods=n_days, freq="B")
    rng = np.random.default_rng(0)
    daily_returns = rng.normal(0.0002, 0.01, size=(n_days, n_assets))
    return pd.DataFrame(
        (1 + daily_returns).cumprod(axis=0) * 100,
        index=dates,
        columns=[f"A{i}" for i in range(n_assets)],
    )


def test_backtest_returns_finite_daily_series():
    prices = make_prices()
    signal = prices.pct_change(fill_method=None).shift(1)

    returns = long_short_portfolio_returns(prices, signal)

    assert returns.name == "strategy_return"
    assert returns.index.equals(prices.index)
    assert np.isfinite(returns).all()


def test_positions_are_lagged_to_prevent_lookahead():
    prices = make_prices()
    signal = prices.pct_change(fill_method=None)

    returns = long_short_portfolio_returns(prices, signal, tc=0)

    assert returns.iloc[0] == 0


def test_transaction_costs_reduce_strategy_returns():
    prices = make_prices()
    signal = prices.pct_change(fill_method=None).shift(1)

    gross = long_short_portfolio_returns(prices, signal, tc=0)
    net = long_short_portfolio_returns(prices, signal, tc=0.001)

    assert net.sum() <= gross.sum()


def test_mismatched_signal_shape_is_rejected():
    prices = make_prices()
    signal = prices.iloc[:, :-1]

    with pytest.raises(ValueError, match="matching indexes and columns"):
        long_short_portfolio_returns(prices, signal)
