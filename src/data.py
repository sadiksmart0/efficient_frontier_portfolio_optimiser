"""
=========================================================
DATA MODULE
=========================================================
Handles:
- price data download
- return computation
=========================================================
"""

import yfinance as yf
import pandas as pd


def download_price_data(tickers, start_date, end_date, price_type="Adj Close"):
    """
    Download historical asset prices from Yahoo Finance.
    """
    data = yf.download(
        tickers,
        start=start_date,
        end=end_date,
        auto_adjust=False
    )[price_type]

    return data.dropna()


def compute_simple_returns(price_data):
    """
    Compute simple percentage returns from price series.
    """
    return price_data.pct_change().dropna()