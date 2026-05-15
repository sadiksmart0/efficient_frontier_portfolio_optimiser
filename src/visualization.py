"""
=========================================================
VISUALIZATION MODULE
=========================================================
Handles:
- Efficient frontier plotting
- Portfolio comparison visualization
=========================================================
"""

import matplotlib.pyplot as plt
import numpy as np


def plot_efficient_frontier(
    eff_frontier_dataframe,
    efficient_points,
    expected_returns,
    simple_returns,
    max_sharpe_std,
    max_sharpe_return,
    min_std,
    min_return
):
    """
    Plot efficient frontier and portfolio results.
    """

    plt.figure(figsize=(12, 7))

    # Simulated portfolios
    scatter = plt.scatter(
        eff_frontier_dataframe["Standard Deviation"],
        eff_frontier_dataframe["Returns"],
        c=eff_frontier_dataframe["Sharpe Ratio"],
        cmap="viridis",
        alpha=0.4
    )

    plt.colorbar(scatter, label="Sharpe Ratio")

    # Individual assets
    asset_vol = simple_returns.std() * np.sqrt(252)

    plt.scatter(
        asset_vol,
        expected_returns,
        color="red",
        label="Individual Assets"
    )

    for asset in expected_returns.index:
        plt.annotate(asset, (asset_vol[asset], expected_returns[asset]))

    # Efficient frontier
    plt.plot(
        efficient_points[:, 0],
        efficient_points[:, 1],
        color="orange",
        label="Efficient Frontier"
    )

    # Max Sharpe
    plt.scatter(
        max_sharpe_std,
        max_sharpe_return,
        color="green",
        marker="*",
        s=300,
        label="Max Sharpe"
    )

    # Min variance
    plt.scatter(
        min_std,
        min_return,
        color="blue",
        marker="*",
        s=300,
        label="Min Variance"
    )

    plt.title("Efficient Frontier")
    plt.xlabel("Volatility")
    plt.ylabel("Return")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()