"""Yahoo Finance price ingestion with a local CSV cache."""

from pathlib import Path
from typing import Sequence

import pandas as pd
import yfinance as yf

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
CACHE_PATH = DATA_DIR / "prices.csv"


def download_prices(
    tickers: Sequence[str],
    period: str = "2y",
    interval: str = "1d",
) -> pd.DataFrame:
    """Download adjusted closing prices and update the local cache."""
    symbols = list(dict.fromkeys(ticker.strip().upper() for ticker in tickers if ticker.strip()))
    if len(symbols) < 2:
        raise ValueError("At least two unique tickers are required")

    downloaded = yf.download(
        symbols,
        period=period,
        interval=interval,
        auto_adjust=True,
        progress=False,
        threads=True,
    )
    if downloaded.empty or "Close" not in downloaded:
        raise RuntimeError("Yahoo Finance returned no closing-price data")

    prices = downloaded["Close"]
    if isinstance(prices, pd.Series):
        prices = prices.to_frame(name=symbols[0])
    prices = prices.reindex(columns=symbols).dropna(axis=1, how="all").dropna(how="all")
    if prices.shape[1] < 2:
        raise RuntimeError("Fewer than two requested tickers returned usable data")

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    prices.to_csv(CACHE_PATH)
    return prices


def load_cached_prices() -> pd.DataFrame:
    """Load the most recently downloaded price matrix."""
    if not CACHE_PATH.exists():
        raise FileNotFoundError("No cached prices are available")
    prices = pd.read_csv(CACHE_PATH, index_col=0, parse_dates=[0])
    if prices.empty:
        raise ValueError("The cached price file is empty")
    return prices
