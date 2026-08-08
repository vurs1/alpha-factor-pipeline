"""Cross-sectional long-short portfolio construction."""

import pandas as pd


def rank_signal(signal: pd.DataFrame) -> pd.DataFrame:
    """Convert raw factor values to daily cross-sectional percentile ranks."""
    if signal.empty:
        raise ValueError("Signal data must not be empty")
    return signal.rank(axis=1, pct=True)


def long_short_portfolio_returns(
    prices: pd.DataFrame,
    signal: pd.DataFrame,
    top_q: float = 0.9,
    bottom_q: float = 0.1,
    tc: float = 0.0005,
) -> pd.Series:
    """Calculate daily net returns for an equal-weight long-short portfolio.

    Positions are lagged by one trading day. ``tc`` is the proportional cost
    charged per unit of portfolio turnover.
    """
    if prices.empty:
        raise ValueError("Price data must not be empty")
    if not prices.index.equals(signal.index) or not prices.columns.equals(signal.columns):
        raise ValueError("Prices and signals must have matching indexes and columns")
    if not 0 <= bottom_q < top_q <= 1:
        raise ValueError("Quantiles must satisfy 0 <= bottom_q < top_q <= 1")
    if tc < 0:
        raise ValueError("Transaction cost must be non-negative")

    returns = prices.pct_change(fill_method=None).fillna(0.0)
    ranks = rank_signal(signal)
    long_mask = ranks >= top_q
    short_mask = ranks <= bottom_q

    long_counts = long_mask.sum(axis=1)
    short_counts = short_mask.sum(axis=1)
    long_weights = long_mask.div(long_counts.where(long_counts.ne(0)), axis=0).fillna(0.0)
    short_weights = short_mask.div(short_counts.where(short_counts.ne(0)), axis=0).fillna(0.0)
    target_positions = long_weights - short_weights

    held_positions = target_positions.shift(1).fillna(0.0)
    gross_returns = (held_positions * returns).sum(axis=1)
    turnover = target_positions.diff().abs().sum(axis=1)

    net_returns = gross_returns - turnover * tc
    net_returns.name = "strategy_return"
    return net_returns
