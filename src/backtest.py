"""Simple vectorized backtester for long-short factor portfolios.
- rank by signal each day
- construct equal-weight top/bottom quantiles
- compute P&L with simple transaction cost model
"""

import numpy as np
import pandas as pd
from typing import Tuple


def rank_signal(signal: pd.DataFrame) -> pd.DataFrame:
    return signal.rank(axis=1, pct=True)


def long_short_portfolio_returns(prices: pd.DataFrame, signal: pd.DataFrame, top_q: float = 0.9, bottom_q: float = 0.1, tc: float = 0.0005) -> pd.Series:
    """Return daily portfolio returns series.
    tc = round-trip transaction cost per trade (proportional)
    """
    rets = prices.pct_change().fillna(0)
    ranks = rank_signal(signal)
    long_mask = ranks >= top_q
    short_mask = ranks <= bottom_q

    # daily positions (equal-weight within side)
    long_w = long_mask.div(long_mask.sum(axis=1), axis=0).fillna(0)
    short_w = short_mask.div(short_mask.sum(axis=1), axis=0).fillna(0)
    pos = long_w - short_w

    # portfolio returns
    prev_pos = pos.shift(1).fillna(0)
    pnl = (prev_pos * rets).sum(axis=1)

    # estimate turnover and apply transaction costs
    turnover = (pos - prev_pos).abs().sum(axis=1)
    pnl_after_tc = pnl - turnover * tc
    return pnl_after_tc.cumsum()


if __name__ == "__main__":
    print("backtest module loaded")
