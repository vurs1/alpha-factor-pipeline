"""Streamlit demo app to showcase the alpha-factor backtest.
Run: streamlit run app.py
"""
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from src.data_downloader import download_prices, load_cached_prices
from src.data_pipeline import compute_momentum, compute_volatility, make_factor_matrix
from src.backtest import long_short_portfolio_returns
from src.utils import cumulative_returns, sharpe_ratio

st.set_page_config(page_title='Alpha Factor Demo', layout='wide')

st.title('Alpha Factor Pipeline — Demo')

with st.sidebar:
    st.header('Data')
    tickers_text = st.text_area('Tickers (comma-separated)', value='AAPL,MSFT,AMZN,GOOGL,META,NVDA,TSLA')
    period = st.selectbox('Period', ['1y','2y','3y'], index=1)
    use_cache = st.checkbox('Use cached data if available', value=True)
    if st.button('Download / Refresh'):
        tickers = [t.strip().upper() for t in tickers_text.split(',') if t.strip()]
        with st.spinner('Downloading prices...'):
            prices = download_prices(tickers, period=period)
        st.success('Downloaded')
        st.session_state['prices'] = prices

if 'prices' not in st.session_state:
    try:
        if use_cache:
            st.session_state['prices'] = load_cached_prices()
        else:
            st.session_state['prices'] = None
    except Exception:
        st.session_state['prices'] = None

prices = st.session_state.get('prices')
if prices is None:
    st.warning('No price data available. Use the sidebar to download.')
    st.stop()

st.subheader('Price sample')
st.dataframe(prices.iloc[-5:])

st.subheader('Compute factors & run backtest')
mom_window = st.slider('Momentum window (days)', 5, 126, 21)
vol_window = st.slider('Vol window', 5, 63, 21)

signal = compute_momentum(prices, window=mom_window)
signal = signal.fillna(0)

cum_pnl = long_short_portfolio_returns(prices, signal, top_q=0.9, bottom_q=0.1, tc=0.0005)
# convert cumulative series (already cumulative in backtest) into daily returns for metrics
daily_returns = cum_pnl.diff().fillna(0)

st.metric('Final cumulative return', f"{cum_pnl.iloc[-1]:.4f}")
st.metric('Sharpe (ann)', f"{sharpe_ratio(daily_returns):.2f}")

st.subheader('Cumulative PnL')
fig, ax = plt.subplots(figsize=(10,4))
ax.plot(cum_pnl.index, cum_pnl.values)
ax.set_title('Cumulative PnL')
ax.grid(True)
st.pyplot(fig)

st.subheader('Factor exposures (last day)')
factors = make_factor_matrix(prices)
last = factors.iloc[-1]
st.bar_chart(last.groupby(lambda c: c.split('__')[-1]).mean())

st.info('To share: deploy this repo to Streamlit Cloud (https://streamlit.io) or run locally and share a screen recording.')
