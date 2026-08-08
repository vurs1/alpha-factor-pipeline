# Alpha Factor Research Pipeline

[![CI](https://github.com/vurs1/alpha-factor-pipeline/actions/workflows/ci.yml/badge.svg)](https://github.com/vurs1/alpha-factor-pipeline/actions/workflows/ci.yml)
[![Python 3.11](https://img.shields.io/badge/python-3.11-3776AB.svg)](https://www.python.org/)

A reproducible research pipeline for testing cross-sectional equity factors. The project downloads market data, constructs momentum and volatility features, forms a market-neutral long-short portfolio, and evaluates performance after transaction costs.

The Streamlit interface makes the research workflow interactive, while the Python modules and tests keep the calculations reusable outside the app.

## What it does

- Downloads adjusted daily prices from Yahoo Finance and caches them locally.
- Computes trailing momentum and realized-volatility factors.
- Ranks securities cross-sectionally on each trading day.
- Builds equal-weight long and short portfolios from configurable quantiles.
- Lags positions by one day to avoid look-ahead bias.
- Applies turnover-based transaction costs.
- Reports cumulative return, annualized return, volatility, Sharpe ratio, and maximum drawdown.
- Supports time-series cross-validation for a random-forest forecasting model.

## Research methodology

The default strategy ranks each security by its trailing return. Securities in the top decile are held long and securities in the bottom decile are held short. Portfolio weights are equal within each side, producing approximately one dollar long and one dollar short for every two dollars of gross exposure.

Signals calculated at the close of day \(t\) are applied to returns on day \(t+1\). Transaction costs are charged against daily portfolio turnover before performance metrics are calculated.

This is a research implementation, not investment advice. Yahoo Finance data may contain revisions, missing observations, or survivorship bias and should not be treated as production-grade market data.

## Project structure

```text
.
├── app.py                    # Streamlit research interface
├── src/
│   ├── backtest.py           # Portfolio construction and cost model
│   ├── data_downloader.py    # Yahoo Finance ingestion and local cache
│   ├── data_pipeline.py      # Returns and factor calculations
│   ├── models.py             # Walk-forward random-forest evaluation
│   └── utils.py              # Performance statistics
├── tests/                    # Unit tests for research calculations
├── notebooks/research.ipynb  # Synthetic-data research walkthrough
├── docs/
│   ├── architecture.md       # Data flow and design decisions
│   └── deploy.md             # Streamlit deployment guide
└── .github/workflows/ci.yml  # Automated test workflow
```

## Run locally

```powershell
git clone https://github.com/vurs1/alpha-factor-pipeline.git
cd alpha-factor-pipeline
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

The app opens at `http://localhost:8501`. Enter a universe of liquid US equities, choose a history length and factor window, then refresh the data to run the strategy.

## Run the tests

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

GitHub Actions runs the same suite on every push and pull request to `main`.

## Modeling module

`src/models.py` provides expanding-window cross-validation with `TimeSeriesSplit`. Each fold trains only on observations that occur before its validation period, reports out-of-sample RMSE, and returns a final model fitted on the complete dataset.

## Deployment

See [`docs/deploy.md`](docs/deploy.md) for Streamlit Community Cloud instructions.
