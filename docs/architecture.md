Alpha Factor Pipeline - Architecture

Goals
- Reproducible factor research workflow
- Walk-forward backtesting with realistic transaction cost model
- Clear, reproducible notebooks and unit tests

Components
- data/ : raw data (csv/parquet), keep out of git for large files
- src.data_pipeline: ingestion, cleaning, factor computation
- src.backtest: vectorized backtester, quantile construction, turnover
- src.models: ML experiments (time-series CV)
- notebooks/: exploratory analysis and walk-through

Next steps
- Add CI: run pytest, flake8, and a minimal notebook execution
- Add a Jupyter demo computing momentum factor, backtest results, and charts
- Add a small sample dataset or automated downloader for reproducibility
