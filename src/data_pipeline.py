"""Minimal data pipeline and factor computations.
This is intentionally concise; extend with real data connectors (yfinance/CCXT/Parquet) and unit tests.
"""

import pandas as pd
import numpy as np
from typing import Tuple


def load_price_csv(path: str) -> pd.DataFrame:
    """Expect DataFrame with Date index and columns as tickers."""
    df = pd.read_csv(path, parse_dates=[0], index_col=0)
    df.sort_index(inplace=True)
    return df


def compute_returns(prices: pd.DataFrame) -> pd.DataFrame:
    return prices.pct_change().fillna(0)


def compute_momentum(prices: pd.DataFrame, window: int = 21) -> pd.DataFrame:
    """Simple past-returns momentum (window trading days)."""
    returns = prices.pct_change(periods=window)
    return returns


def compute_volatility(returns: pd.DataFrame, window: int = 21) -> pd.DataFrame:
    return returns.rolling(window).std()


def compute_size(market_caps: pd.DataFrame) -> pd.DataFrame:
    # size factor placeholder: log market cap
    return np.log(market_caps)


def make_factor_matrix(prices: pd.DataFrame, market_caps: pd.DataFrame = None) -> pd.DataFrame:
    r = compute_returns(prices)
    mom = compute_momentum(prices)
    vol = compute_volatility(r)
    factors = pd.concat({"momentum": mom, "volatility": vol}, axis=1)
    # flatten MultiIndex cols to ticker__factor
    factors.columns = [f"{t}__{f}" for f, t in factors.columns]
    return factors


if __name__ == "__main__":
    print("data_pipeline module loaded")
