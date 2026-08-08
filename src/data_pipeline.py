"""Price cleaning and cross-sectional factor calculations."""

import numpy as np
import pandas as pd


def load_price_csv(path: str) -> pd.DataFrame:
    """Load a date-indexed matrix of security prices."""
    prices = pd.read_csv(path, parse_dates=[0], index_col=0).sort_index()
    if prices.empty:
        raise ValueError("Price file contains no observations")
    return prices


def compute_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Calculate simple daily returns."""
    return prices.pct_change(fill_method=None)


def compute_momentum(prices: pd.DataFrame, window: int = 21) -> pd.DataFrame:
    """Calculate trailing total return over ``window`` trading days."""
    if window < 1:
        raise ValueError("Momentum window must be positive")
    return prices.pct_change(periods=window, fill_method=None)


def compute_volatility(returns: pd.DataFrame, window: int = 21) -> pd.DataFrame:
    """Calculate trailing daily return volatility."""
    if window < 2:
        raise ValueError("Volatility window must be at least two days")
    return returns.rolling(window).std()


def compute_size(market_caps: pd.DataFrame) -> pd.DataFrame:
    """Calculate log market capitalization."""
    if (market_caps <= 0).any().any():
        raise ValueError("Market capitalizations must be positive")
    return np.log(market_caps)


def make_factor_matrix(
    prices: pd.DataFrame,
    market_caps: pd.DataFrame | None = None,
    momentum_window: int = 21,
    volatility_window: int = 21,
) -> pd.DataFrame:
    """Build a flat feature matrix with ``ticker__factor`` columns."""
    returns = compute_returns(prices)
    factors = {
        "momentum": compute_momentum(prices, momentum_window),
        "volatility": compute_volatility(returns, volatility_window),
    }
    if market_caps is not None:
        factors["size"] = compute_size(market_caps)

    matrix = pd.concat(factors, axis=1)
    matrix.columns = [f"{ticker}__{factor}" for factor, ticker in matrix.columns]
    return matrix
