"""Performance statistics for daily strategy returns."""

import numpy as np
import pandas as pd


def cumulative_returns(returns: pd.Series) -> pd.Series:
    """Compound a daily return series."""
    return (1.0 + returns.fillna(0.0)).cumprod() - 1.0


def annualized_return(returns: pd.Series, periods_per_year: int = 252) -> float:
    """Calculate compound annual growth from periodic returns."""
    clean = returns.dropna()
    if clean.empty:
        return np.nan
    return (1.0 + clean).prod() ** (periods_per_year / len(clean)) - 1.0


def annualized_volatility(returns: pd.Series, periods_per_year: int = 252) -> float:
    """Calculate annualized standard deviation."""
    return returns.dropna().std(ddof=1) * np.sqrt(periods_per_year)


def sharpe_ratio(
    returns: pd.Series,
    risk_free_rate: float = 0.0,
    periods_per_year: int = 252,
) -> float:
    """Calculate the annualized Sharpe ratio."""
    clean = returns.dropna()
    volatility = clean.std(ddof=1)
    if clean.empty or volatility == 0:
        return np.nan
    excess_daily = clean.mean() - risk_free_rate / periods_per_year
    return excess_daily / volatility * np.sqrt(periods_per_year)


def max_drawdown(returns: pd.Series) -> float:
    """Calculate the worst peak-to-trough decline."""
    wealth = (1.0 + returns.fillna(0.0)).cumprod()
    drawdown = wealth / wealth.cummax() - 1.0
    return drawdown.min()
