"""Interactive interface for the alpha factor research pipeline."""

import matplotlib.pyplot as plt
import streamlit as st

from src.backtest import long_short_portfolio_returns
from src.data_downloader import download_prices, load_cached_prices
from src.data_pipeline import compute_momentum, make_factor_matrix
from src.utils import (
    annualized_return,
    annualized_volatility,
    cumulative_returns,
    max_drawdown,
    sharpe_ratio,
)

st.set_page_config(
    page_title="Alpha Factor Research",
    page_icon="📈",
    layout="wide",
)

st.title("Alpha Factor Research Pipeline")
st.caption(
    "Cross-sectional momentum research with lagged execution, "
    "turnover-based costs, and reproducible performance analysis."
)

with st.sidebar:
    st.header("Research parameters")
    tickers_text = st.text_area(
        "Equity universe",
        value="AAPL, MSFT, AMZN, GOOGL, META, NVDA, TSLA, JPM, XOM, JNJ",
        help="Enter at least two comma-separated ticker symbols.",
    )
    period = st.selectbox("Price history", ["1y", "2y", "3y", "5y"], index=1)
    momentum_window = st.slider("Momentum window (trading days)", 5, 126, 21)
    transaction_cost_bps = st.slider("Cost per unit turnover (bps)", 0, 25, 5)
    refresh = st.button("Refresh market data", type="primary", use_container_width=True)

tickers = [ticker.strip().upper() for ticker in tickers_text.split(",") if ticker.strip()]

if refresh:
    try:
        with st.spinner("Downloading adjusted prices..."):
            st.session_state["prices"] = download_prices(tickers, period=period)
    except (ValueError, RuntimeError) as error:
        st.error(str(error))
        st.stop()

if "prices" not in st.session_state:
    try:
        st.session_state["prices"] = load_cached_prices()
    except FileNotFoundError:
        st.info("Choose a universe and refresh market data to begin.")
        st.stop()

prices = st.session_state["prices"]
signal = compute_momentum(prices, window=momentum_window)
daily_returns = long_short_portfolio_returns(
    prices,
    signal,
    top_q=0.9,
    bottom_q=0.1,
    tc=transaction_cost_bps / 10_000,
)
equity_curve = cumulative_returns(daily_returns)

metric_columns = st.columns(5)
metric_columns[0].metric("Total return", f"{equity_curve.iloc[-1]:.1%}")
metric_columns[1].metric("Annualized return", f"{annualized_return(daily_returns):.1%}")
metric_columns[2].metric("Annualized volatility", f"{annualized_volatility(daily_returns):.1%}")
metric_columns[3].metric("Sharpe ratio", f"{sharpe_ratio(daily_returns):.2f}")
metric_columns[4].metric("Maximum drawdown", f"{max_drawdown(daily_returns):.1%}")

st.subheader("Strategy performance")
figure, axis = plt.subplots(figsize=(11, 4.5))
axis.plot(equity_curve.index, equity_curve.values, color="#7c3aed", linewidth=2)
axis.axhline(0, color="#64748b", linewidth=0.8)
axis.set_ylabel("Cumulative return")
axis.grid(alpha=0.2)
figure.tight_layout()
st.pyplot(figure)

left_column, right_column = st.columns([3, 2])
with left_column:
    st.subheader("Recent adjusted prices")
    st.dataframe(prices.tail(10), use_container_width=True)

with right_column:
    st.subheader("Latest factor snapshot")
    factors = make_factor_matrix(
        prices,
        momentum_window=momentum_window,
        volatility_window=momentum_window,
    )
    latest = factors.iloc[-1]
    factor_summary = latest.groupby(lambda column: column.split("__")[-1]).mean()
    st.bar_chart(factor_summary)

with st.expander("Methodology and assumptions"):
    st.markdown(
        """
        - Securities are ranked by trailing total return on each date.
        - The top decile is held long and the bottom decile is held short.
        - Each side is equal weighted and positions are applied one day later.
        - Trading costs are proportional to the absolute daily change in weights.
        - Metrics are calculated from daily net strategy returns using 252 periods per year.

        This application is for research and educational use only. Results are sensitive
        to the selected universe, date range, data quality, and transaction-cost assumption.
        """
    )
