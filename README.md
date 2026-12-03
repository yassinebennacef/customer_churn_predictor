# Customer Churn Predictor & Revenue at Risk

End-to-end churn prediction project: PostgreSQL data model, machine-learning pipeline
(logistic regression baseline, XGBoost + SMOTE, SHAP), a FastAPI backend and a React dashboard
that turns churn probabilities into a business number:

> **Revenue at risk = churn probability × monthly revenue**, aggregated by customer segment.

Data: the public Kaggle **Telco Customer Churn** dataset (IBM sample, 7,043 customers, 26.5% churn).

## Stack

| Layer | Tools |
|---|---|
| Database | PostgreSQL, SQLAlchemy 2.0 (async), Alembic |
| Machine learning | scikit-learn, XGBoost, imbalanced-learn (SMOTE), SHAP |
| API | FastAPI, asyncpg |
| Frontend | React (Vite), Recharts, Axios |

## Project structure

```
backend/
  app/
    api/routes/      predict.py, customers.py, revenue.py
    db/              models.py (5 tables), session.py, crud.py
    ml/              train.py, predict.py, preprocessing.py, revenue_at_risk.py,
                     load_kaggle_data.py, score_all.py, export_customers.py
    models/          xgb_model.pkl, encoders.pkl (trained model)
  notebooks/         01_eda.ipynb, 02_evaluation_shap.ipynb
  data/              see data/README.md (data is not committed)
frontend/            React dashboard (Dashboard, Customer search)
docs/PROJECT_JOURNAL.md
```

## Setup

```bash
# Backend
cd backend
python -m venv venv
venv\Scripts\activate            # Windows  (Linux/macOS: source venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env           # then set your PostgreSQL password in .env

# Create the database "sttl_project" in PostgreSQL, then load the data
python -m app.ml.load_kaggle_data --csv data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv

# Optional: retrain (run notebooks/01_eda.ipynb first to build features.csv)
python -m app.ml.train

# Start the API (Swagger UI at http://localhost:8000/docs)
uvicorn app.main:app --reload
```

```bash
# Frontend (http://localhost:5173)
cd frontend
npm install
npm run dev
```

## Scoring and exporting customers

```bash
cd backend
python -m app.ml.score_all          # score every customer that has no prediction yet
python -m app.ml.export_customers   # write customers_export.csv (UUID, segment, revenue, latest prediction)
```

## API

| Method | Path | Description |
|---|---|---|
| POST | `/predict` | Score one customer (`{"customer_id": "<uuid>"}`), store the prediction |
| POST | `/predict/batch` | Not implemented yet |
| GET | `/customers/{id}/risk` | Segment, revenue, latest probability and revenue at risk |
| GET | `/revenue-at-risk` | Total, by segment, number of high-risk customers (p ≥ 0.5) |
| GET | `/health` | Status |

## Results (test set, 20% stratified split)

| Model | Accuracy | ROC-AUC |
|---|---|---|
| Logistic regression (baseline) | 76.9% | ≈ 0.84 |
| XGBoost + SMOTE | 76.8% | ≈ 0.83 |

XGBoost did not beat the logistic regression baseline on this dataset: most of the signal is in a
few features (contract type, tenure, monthly charges, internet service). SHAP plots are in
`notebooks/02_evaluation_shap.ipynb`.

## Known limitations

- The live scoring (`ChurnPredictor.predict_one`) reads tenure, monthly fee and contract from the
  database and uses default values for the other 15 features, so live probabilities are higher
  than the notebook's. Next step: store all features per customer.
- SMOTE shifts predicted probabilities upward; they should be recalibrated before being
  multiplied by revenue.
- `/revenue-at-risk` sums every prediction row, so scoring a customer twice counts them twice.
- Amounts come from the dataset (US dollars); the dashboard labels them TND.
- No automated tests yet; batch scoring endpoint not implemented.
