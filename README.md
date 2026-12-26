[![Validate notebooks](https://github.com/Praveenchand2003/crypto-market-analysis-and-prediction/actions/workflows/validate-notebooks.yml/badge.svg)](https://github.com/Praveenchand2003/crypto-market-analysis-and-prediction/actions/workflows/validate-notebooks.yml)

# Cryptocurrency Market Analysis and Prediction

A notebook-based research project exploring price behaviour, volatility, market features, trading-volume relationships, anomalies, and seasonal patterns across cryptocurrencies.

## Research questions

1. **Price trends:** How does a market-level indexed price trend evolve over time?
2. **Volatility:** How does the median daily return and its rolling volatility change?
3. **Feature importance:** Which available market features help explain observed closing-price variation? This is descriptive model-based importance, not causal evidence.
4. **Prediction:** How well do regression models predict next-day percentage returns compared with a zero-return baseline?
5. **Trading volume:** How is within-coin trading-volume change associated with next-day returns?
6. **Anomaly detection:** Which within-coin daily returns are unusually large under a z-score rule?
7. **Seasonality:** Are there recurring weekday or month patterns in indexed market prices?

## Repository contents

| Notebook | Research focus |
|---|---|
| `RQ1 Price Trend Analysis.ipynb` | Indexed price trends and moving averages |
| `rq2-volatility-modeling.ipynb` | Rolling volatility of daily returns |
| `rq3-feature-importance-for-price-prediction.ipynb` | Random Forest feature importance |
| `rq4-how-accurately-can-machine-learning-models.ipynb` | Next-day return prediction and baseline comparison |
| `rq5-impact-of-trading-volume.ipynb` | Per-coin volume/return correlations |
| `rq6-anomaly-detection.ipynb` | Unusual within-coin returns |
| `rq7-seasonal-patterns.ipynb` | Weekday/month patterns and STL decomposition |

## Dataset

The project uses the [Top 100 Cryptocurrencies Daily Price Data (2025)](https://www.kaggle.com/datasets/mihikaajayjadhav/top-100-cryptocurrencies-daily-price-data-2025) dataset.

Download `crypto_historical_365days.csv` and either attach it to Kaggle Notebooks or place it in a local `data/` directory. The notebooks also support the `CRYPTO_DATA_PATH` environment variable for a custom file location.

## Setup

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
```

Activate the environment:

- Windows: `.venv\\Scripts\\activate`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies and launch Jupyter:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
jupyter lab
```

Open a notebook and run its cells from top to bottom. Generated tables and figures are saved to Kaggle's working directory when available, or to a local `outputs/` directory.

## Methodology notes

- Coins have very different nominal price scales. RQ1 and RQ7 normalize each coin to an initial index of 100 before aggregating.
- RQ2 calculates returns within each coin before aggregating market-level volatility.
- RQ4 uses a chronological holdout with a one-day embargo and predicts percentage returns, making cross-coin error comparisons more meaningful than raw-price errors.
- RQ5 calculates correlations separately for each coin. Correlation does not establish that volume changes cause price movements.
- RQ6 is a retrospective z-score screen; it is not a real-time trading signal.
- RQ7's weekday/month averages are descriptive. A single year of data is not enough to establish stable recurring seasonal effects.

## Reproducibility and limitations

Results depend on the dataset version, missing-value handling, and model settings. Rerun notebooks before quoting metrics. Do not interpret exploratory correlations, feature importance, or anomaly flags as investment recommendations.

## Author

**Praveen Chand Somarouthu**

## Notebook validation

Run `python scripts/validate_notebooks.py` to check notebook JSON and Python cell syntax locally. GitHub Actions runs the same check on pushes and pull requests.
