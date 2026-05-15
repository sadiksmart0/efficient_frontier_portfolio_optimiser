"""
=========================================================
PORTFOLIO SIMULATION MODULE
=========================================================
Handles:
- random portfolio generation (Dirichlet sampling)
- Monte Carlo simulation of portfolios
=========================================================
"""

import numpy as np
import pandas as pd


def simulate_random_portfolios(n_portfolios, expected_returns, cov_matrix, n_assets):
    """
    Simulate random portfolios and compute return/risk pairs.
    """

    weights = np.random.dirichlet(
        np.ones(n_assets) * 0.7,
        size=n_portfolios
    )

    results = []

    for w in weights:
        port_return = w @ expected_returns
        port_std = np.sqrt(w.T @ cov_matrix @ w)

        results.append([port_return, port_std])

    return pd.DataFrame(
        results,
        columns=["Returns", "Standard Deviation"]
    )