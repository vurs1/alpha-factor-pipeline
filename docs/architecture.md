# Architecture

## Data flow

1. `src/data_downloader.py` requests adjusted daily prices from Yahoo Finance and writes the cleaned price matrix to `data/prices.csv`.
2. `src/data_pipeline.py` converts prices into daily returns, trailing momentum, and rolling volatility.
3. `src/backtest.py` ranks the selected signal across securities, constructs equal-weight long and short books, lags positions, and subtracts turnover-based costs.
4. `src/utils.py` compounds daily returns and calculates risk and performance statistics.
5. `app.py` connects those modules in an interactive Streamlit workflow.

## Backtest design

- **Signal timing:** Positions are shifted one day so a close-to-close signal does not trade against the return used to calculate it.
- **Portfolio construction:** Long and short books are independently normalized. This produces balanced directional exposure when both books contain securities.
- **Transaction costs:** Costs are proportional to the absolute change in target weights.
- **Missing data:** Factor ranks ignore unavailable observations. Price columns with no downloaded observations are removed during ingestion.
- **Reproducibility:** Unit tests cover portfolio behavior and statistics, and GitHub Actions runs them on each change to `main`.

## Modeling

The optional modeling module uses expanding-window time-series splits. Validation observations always occur after their associated training observations, preserving temporal order during model evaluation.

## Boundaries

The pipeline is intended for research rather than live execution. It does not model borrow availability, market impact, corporate-action edge cases, point-in-time index membership, or intraday fills.
