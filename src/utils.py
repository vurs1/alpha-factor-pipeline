"""Performance metrics and plotting helpers."""
import numpy as np
import pandas as pd


def cumulative_returns(returns: pd.Series) -> pd.Series:
    return (1 + returns).cumprod() - 1


def annualized_return(returns: pd.Series, periods_per_year: int = 252) -> float:
    cum = (1 + returns).prod()
    n = returns.shape[0]
    return cum ** (periods_per_year / n) - 1


def annualized_vol(returns: pd.Series, periods_per_year: int = 252) -> float:
    return returns.std() * np.sqrt(periods_per_year)


def sharpe_ratio(returns: pd.Series, risk_free_rate: float = 0.0, periods_per_year: int = 252) -> float:
    ar = annualized_return(returns, periods_per_year)
    av = annualized_vol(returns, periods_per_year)
    if av == 0:
        return np.nan
    return (ar - risk_free_rate) / av
