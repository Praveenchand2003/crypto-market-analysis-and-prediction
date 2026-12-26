# Cryptocurrency Market Analysis and Prediction

A research-oriented data analysis project exploring cryptocurrency price behaviour through statistical analysis, visualisation, and machine learning.

## Project scope

The notebooks are organised around seven research questions:

1. Price trends across the observation period
2. Volatility patterns over time
3. Feature importance for closing-price analysis
4. Machine-learning price prediction
5. Trading-volume and price relationships
6. Anomaly detection for unusual market movements
7. Weekly and monthly seasonal patterns

## Repository contents

| Notebook | Focus |
|---|---|
| `RQ1 Price Trend Analysis.ipynb` | Price trend exploration |
| `rq2-volatility-modeling.ipynb` | Volatility analysis |
| `rq3-feature-importance-for-price-prediction.ipynb` | Feature importance |
| `rq4-how-accurately-can-machine-learning-models.ipynb` | Prediction evaluation |
| `rq5-impact-of-trading-volume.ipynb` | Volume-price relationship |
| `rq6-anomaly-detection.ipynb` | Anomaly detection |
| `rq7-seasonal-patterns.ipynb` | Seasonality analysis |

## Dataset

The project uses the [Top 100 Cryptocurrencies Daily Price Data (2025)](https://www.kaggle.com/datasets/mihikaajayjadhav/top-100-cryptocurrencies-daily-price-data-2025) dataset.

1. Download the dataset from Kaggle.
2. Place the extracted data files in a local `data/` directory, or attach the dataset through Kaggle Notebooks.
3. If a notebook expects a different path or filename, update its dataset path before running it.

Do not commit large raw datasets or API keys to this repository.

## Setup

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
```

Activate the environment:

- Windows: `.venv\\Scripts\\activate`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Start Jupyter:

```bash
jupyter lab
```

Open a notebook and run its cells from top to bottom. Run each research notebook independently unless it explicitly documents a dependency on another notebook.

## Outputs

Depending on the notebook, the analysis may produce data summaries, charts, model predictions, and evaluation results. Consult each notebook for its exact methodology and outputs.

## Reproducibility notes

- Results depend on the dataset version, selected date range, preprocessing, and model settings.
- Record random seeds and package versions when reporting model comparisons.
- Use chronological train/test splits for time-series prediction to avoid leaking future information into training.
- Treat model predictions as experimental analysis, not financial advice.

## Current limitations

This repository is notebook-based. A consolidated command-line pipeline, automated tests, and a packaged application are not currently documented here. Performance metrics should be added only after rerunning the notebooks and verifying the outputs.

## Author

**Praveen Chand Somarouthu**
