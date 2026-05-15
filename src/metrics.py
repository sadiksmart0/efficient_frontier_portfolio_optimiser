"""
=========================================================
PORTFOLIO METRICS MODULE
=========================================================
Handles:
- return & risk computation
- Sharpe ratio
=========================================================
"""

import numpy as np


def get_portfolio_stats(weights, expected_returns, cov_matrix):
    """
    Compute portfolio return and volatility.
    """
    portfolio_return = expected_returns @ weights
    portfolio_std = np.sqrt(weights.T @ cov_matrix @ weights)

    return portfolio_return, portfolio_std


def portfolio_sharpe_ratio(portfolio_return, portfolio_std, risk_free_rate=0.02):
    """
    Compute Sharpe ratio.
    """
    return (portfolio_return - risk_free_rate) / portfolio_std