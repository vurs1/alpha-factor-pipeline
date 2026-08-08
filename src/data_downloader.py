"""Download price data and cache to data/prices.csv using yfinance.
"""
import yfinance as yf
import pandas as pd
from pathlib import Path
from typing import List

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)


def download_prices(tickers: List[str], period: str = "2y", interval: str = "1d") -> pd.DataFrame:
    """Download Adjusted Close prices for tickers and save to data/prices.csv.
    Returns DataFrame with Date index and tickers as columns.
    """
    tickers = [t.upper() for t in tickers]
    df = yf.download(tickers, period=period, interval=interval, progress=False, threads=True)["Adj Close"]
    # If single ticker, ensure DataFrame
    if isinstance(df, pd.Series):
        df = df.to_frame()
    df.dropna(how="all", inplace=True)
    out_path = DATA_DIR / "prices.csv"
    df.to_csv(out_path)
    return df


def load_cached_prices() -> pd.DataFrame:
    p = DATA_DIR / "prices.csv"
    if not p.exists():
        raise FileNotFoundError("Cached prices not found; run download_prices first")
    return pd.read_csv(p, index_col=0, parse_dates=[0])


if __name__ == "__main__":
    # example tickers
    tickers = [
        'AAPL','MSFT','AMZN','GOOGL','META','NVDA','TSLA','JPM','JNJ','V',
        'PG','UNH','MA','HD','DIS','BAC','XOM','ADBE','CRM','NFLX'
    ]
    print('Downloading prices...')
    df = download_prices(tickers, period='2y')
    print('Saved to', (DATA_DIR / 'prices.csv'))
