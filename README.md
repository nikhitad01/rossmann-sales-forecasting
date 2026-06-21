# Retail Demand Forecasting — Rossmann Store Sales

## Problem Statement
Retail chains lose money two ways from poor demand forecasting: **overstocking**
(wasted capital, expired/unsold inventory) and **understocking** (lost sales, empty
shelves). This project builds a daily sales forecasting model for Rossmann, a
1,000+ store European drugstore chain, to help stores plan inventory more accurately.

## Dataset
- Source: [Rossmann Store Sales (Kaggle)](https://www.kaggle.com/c/rossmann-store-sales)
- ~1,115 stores, ~3 years of daily sales history
- Features: promotions, holidays, store type, assortment, competition distance

## Approach
1. **EDA** — identified weekly seasonality, a **38.8% sales lift during promotions**
   ($5,929 → $8,228 average daily sales), and store-type variation in sales patterns.
2. **Feature Engineering** — lag features (7/14-day), rolling averages (7/30-day),
   calendar features (day of week, month, holiday flags).
3. **Modeling** — compared three approaches:
   - Naive baseline (last week, same day)
   - Holt-Winters Exponential Smoothing (classical time series)
   - LightGBM with engineered lag/rolling features
4. **Validation** — used **time-based train/test splits** and **walk-forward
   cross-validation** (not random k-fold), since random splits leak future
   information into training for time series data.

## Results

| Model | RMSPE | MAPE |
|---|---|---|
| Naive Baseline | 48.9% | 37.6% |
| Holt-Winters | 34.3% | — |
| **LightGBM** | **15.9%** | **10.7%** |

- LightGBM reduces forecasting error by **67.6%** vs. naive baseline and **53.8%**
  vs. Holt-Winters.
- **Walk-forward CV across 3 time folds**: average RMSPE of **18.0% (± 1.4%)** —
  low variance confirms the model generalizes across different time periods,
  not just one lucky test split.

## Business Impact
RMSPE is a forecast-accuracy metric, not a direct cost figure — translating it into
exact savings would require the business's real margins and holding costs. That said,
lower forecast error directly reduces both overstock costs (capital tied up in excess
inventory) and stockout costs (lost sales from empty shelves). Even a conservative
fraction of this 67.6% error reduction represents a meaningful operational improvement
applied across 1,000+ stores.

## Key Technical Decisions
- **Time-based splitting, not random**: random splits would let the model "see the
  future" during training, producing falsely optimistic accuracy.
- **Walk-forward validation**: tested the model across 3 different rolling time
  windows to confirm stability rather than relying on a single test split.
- **RMSPE as primary metric**: matches the original Kaggle competition metric and
  better reflects relative error across stores with very different sales volumes
  than a raw absolute error metric would.

## What I'd Do With More Time
- Add external data (weather, local events) — likely a meaningful driver of demand
  not captured in this dataset.
- Try hierarchical/grouped forecasting (e.g., LightGBM with store-cluster features)
  to handle store-type heterogeneity better.
- Tune LightGBM hyperparameters via proper time-series-aware grid/Bayesian search.
- Build store-segment-specific models, since the boxplot EDA showed meaningfully
  different sales distributions by store type.

## Project Structure
rossmann-sales-forecasting/

├── data/

│   ├── raw/              # train.csv, store.csv (download from Kaggle)

│   └── processed/        # cleaned & feature-engineered intermediate files

├── notebooks/

│   ├── 01_eda.ipynb

│   ├── 02_feature_engineering.ipynb

│   └── 03_modeling.ipynb

├── models/

│   └── rossmann_lgb_model.pkl

├── app/

│   └── streamlit_app.py

└── requirements.txt

## How to Run
```bash
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
jupyter notebook
```
Run notebooks in order: `01_eda.ipynb` → `02_feature_engineering.ipynb` → `03_modeling.ipynb`

## Tech Stack
Python, pandas, LightGBM, statsmodels, scikit-learn, Streamlit


