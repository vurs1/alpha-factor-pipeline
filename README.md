Alpha Factor Research Pipeline

This repo is a scaffold for an interview-ready quantitative finance project focusing on alpha factor research: data ingestion, factor construction, walk-forward backtesting, and simple ML for forecasting.

Contents
- src/data_pipeline.py — data loading & factor computation (momentum, volatility, size)
- src/backtest.py — vectorized backtester with transaction cost model and walk-forward split
- src/models.py — ML training/evaluation skeleton
- tests/test_backtest.py — basic unit tests
- docs/architecture.md — design and next steps

Quick start
1. python -m venv .venv && .\.venv\Scripts\pip install -r requirements.txt
2. Run example usage in src/backtest.py or open notebooks/ for demos

Demo notebook
- Open notebooks/demo.ipynb to generate synthetic data, compute a momentum factor, run the vectorized backtest, and plot cumulative returns.

Next: add real data connector, CI, notebook walkthrough, and polished README with results.

Full project included
- Real data downloader: src/data_downloader.py (yfinance) — caches to data/prices.csv
- Streamlit demo: app.py — run `streamlit run app.py` to explore factor/backtest interactively
- CI workflow: .github/workflows/ci.yml runs pytest
- Utilities: src/utils.py (performance metrics)
- Notebook: notebooks/demo.ipynb demonstrating synthetic and real-data flow

Deploy demo
- Streamlit Cloud: push repo to GitHub and connect at https://share.streamlit.io to publish app quickly.
- Alternatively run locally and record a short demo video to include in README.
