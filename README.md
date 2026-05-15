# Efficient Frontier Portfolio Optimization

A quantitative finance project implementing Modern Portfolio Theory (MPT), portfolio optimization, and Efficient Frontier analysis using Python.

This project simulates thousands of portfolios using the Dirichlet probability distribution and applies constrained optimization techniques to identify:

- Global Minimum Variance Portfolio
- Maximum Sharpe Ratio Portfolio
- Efficient Frontier portfolios

The project is structured as a modular research repository following professional quantitative research and Python engineering practices.

---

## Project Overview

This project explores portfolio optimization under the mean-variance optimization framework introduced by Harry Markowitz.

Using historical market data, the system:

- Downloads financial market data
- Computes asset returns and covariance matrices
- Simulates random portfolio allocations
- Optimizes portfolio weights
- Visualizes the Efficient Frontier
- Evaluates risk-adjusted performance using the Sharpe Ratio

---

## Features

- Historical market data retrieval with `yfinance`
- Portfolio return and volatility estimation
- Dirichlet-distributed random portfolio simulation
- Efficient Frontier construction
- Global Minimum Variance optimization
- Maximum Sharpe Ratio optimization
- Portfolio allocation analysis
- Professional modular code structure
- Visualization of optimized portfolios

---

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- SciPy
- yFinance

---

## Mathematical Concepts

This project implements several important quantitative finance concepts:

### Portfolio Return

\[
E[R_p] = w^T \mu
\]

### Portfolio Volatility

\[
\sigma_p = \sqrt{w^T \Sigma w}
\]

### Sharpe Ratio

\[
S = \frac{E[R_p] - r_f}{\sigma_p}
\]

### Optimization Objectives

- Minimize portfolio variance
- Maximize Sharpe ratio
- Generate Efficient Frontier portfolios

---

## Project Structure

```text
efficient_frontier_portfolio_optimiser/
│
├── notebooks/
│   └── Efficient_Frontier_Portfolio_Optimization.ipynb
│
├── src/
│   ├── __init__.py
│   ├── data.py
│   ├── metrics.py
│   ├── optimization.py
│   ├── simulation.py
│   └── visualization.py
│
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

## Example Visualization

The project visualizes:

- Simulated portfolios
- Efficient Frontier
- Maximum Sharpe portfolio
- Minimum Variance portfolio
- Individual asset risk-return profiles

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/efficient_frontier_portfolio_optimiser.git
```

Move into the project directory:

```bash
cd efficient_frontier_portfolio_optimiser
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install the package in editable mode:

```bash
pip install -e .
```

---

## Running the Notebook

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open:

```text
notebooks/Efficient_Frontier_Portfolio_Optimization.ipynb
```

---

## Future Improvements

Potential future enhancements include:

- Black-Litterman Optimization
- CVaR Optimization
- Bayesian Portfolio Optimization
- Monte Carlo Backtesting
- Rolling Covariance Estimation
- Portfolio Rebalancing Engine
- Streamlit Dashboard Deployment
- Factor Models (Fama-French)

---

## Key Learning Outcomes

This project demonstrates:

- Quantitative finance fundamentals
- Portfolio optimization techniques
- Numerical optimization using SciPy
- Financial data analysis
- Scientific Python programming
- Modular software engineering practices

---

## Author

Abubakar Muktar

Master's in Data Science & Analytics  
Background in Computer Science, Quantitative Finance, and Portfolio Optimization

---

## License

This project is licensed under the MIT License.