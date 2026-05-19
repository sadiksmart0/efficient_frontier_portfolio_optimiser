"""
=========================================================
PORTFOLIO OPTIMIZATION MODULE
=========================================================
Handles:
- minimum variance optimization
- maximum Sharpe optimization
- generic optimizer engine
=========================================================
"""

import numpy as np
from scipy.optimize import minimize

from metrics import get_portfolio_stats


def minimum_variance(weights, expected_returns, cov_matrix):
    """
    Objective: minimize portfolio volatility.
    """
    return get_portfolio_stats(weights, expected_returns, cov_matrix)[1]


def negative_sharpe_ratio(weights, expected_returns, cov_matrix, risk_free_rate=0.02):
    """
    Objective: maximize Sharpe ratio (via minimization).
    """
    port_return, port_std = get_portfolio_stats(
        weights, expected_returns, cov_matrix
    )

    return -(port_return - risk_free_rate) / port_std


def optimize_portfolio(objective_function, expected_returns, cov_matrix, additional_constraints=(), risk_free_rate=0.02):
    """
    Generic constrained portfolio optimizer.
    """

    n_assets = len(expected_returns)
    init_weights = np.ones(n_assets) / n_assets

    constraints = (
        {'type': 'eq', 'fun': lambda w: np.sum(w) - 1},
    ) + additional_constraints

    bounds = tuple((0, 1) for _ in range(n_assets))

    if objective_function == negative_sharpe_ratio:
        args = (expected_returns, cov_matrix, risk_free_rate)
    else:
        args = (expected_returns, cov_matrix)

    result = minimize(
        objective_function,
        x0=init_weights,
        args=args,
        method="SLSQP",
        bounds=bounds,
        constraints=constraints
    )

    return result


def get_efficient_frontier(
    expected_returns,
    cov_matrix,
    min_return,
    max_return,
    n_points=100
):
    """
    Construct efficient frontier portfolios.
    """

    target_returns = np.linspace(
        min_return,
        max_return,
        n_points
    )

    efficient_portfolios = []

    for target_return in target_returns:

        constraints = (
            {
                "type": "eq",
                "fun": lambda w:
                    get_portfolio_stats(
                        w,
                        expected_returns,
                        cov_matrix
                    )[0] - target_return
            },
        )

        result = optimize_portfolio(
            minimum_variance,
            expected_returns,
            cov_matrix,
            additional_constraints=constraints
        )

        weights = result.x

        portfolio_return, portfolio_std = (
            get_portfolio_stats(
                weights,
                expected_returns,
                cov_matrix
            )
        )

        efficient_portfolios.append([
            portfolio_std,
            portfolio_return
        ])

    return np.array(efficient_portfolios)