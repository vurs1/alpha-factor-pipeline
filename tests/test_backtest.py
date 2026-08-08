import pandas as pd
import numpy as np
from src.backtest import long_short_portfolio_returns


def make_dummy_prices(n_days=60, n_assets=5):
    dates = pd.date_range('2020-01-01', periods=n_days, freq='B')
    rng = np.random.default_rng(0)
    prices = pd.DataFrame(rng.lognormal(mean=0.0002, sigma=0.01, size=(n_days, n_assets)).cumprod(axis=0)*100,
                          index=dates, columns=[f'A{i}' for i in range(n_assets)])
    return prices


def test_backtest_runs():
    prices = make_dummy_prices()
    # simple signal: yesterday return
    signal = prices.pct_change().shift(1).fillna(0)
    cum_pnl = long_short_portfolio_returns(prices, signal)
    assert isinstance(cum_pnl, pd.Series)
    # cumulative should be numeric and finite
    assert np.isfinite(cum_pnl.dropna()).all()
