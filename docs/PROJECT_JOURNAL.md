# Customer Churn Prediction & Revenue Impact Dashboard
**SOTETEL Tunisie — Summer Internship 2026**

Full project journal — from empty folder to working end-to-end stack.

---

## 1. What we built

A full-stack predictive analytics platform that:

1. Ingests customer data into PostgreSQL
2. Trains an XGBoost churn model with SMOTE for class imbalance
3. Explains predictions with SHAP
4. Computes **Revenue at Risk** = `churn_probability × monthly_revenue` (the project's differentiator)
5. Serves predictions through a FastAPI backend
6. Displays results in a React dashboard styled to match SOTETEL corporate branding

---

## 2. Final stack

| Layer | Choice |
|---|---|
| Database | PostgreSQL (local) — DB name: `sttl_project` |
| ORM | SQLAlchemy 2.0 async + Alembic |
| ML | scikit-learn (LogReg baseline), XGBoost, imbalanced-learn (SMOTE) |
| Explainability | SHAP |
| Backend | FastAPI + asyncpg |
| Frontend | React (Vite) + recharts + axios + react-router-dom |
| Styling | Poppins font, SOTETEL blue (#003D7A) + orange (#F7941D) |

---

## 3. Project structure

```
Project/
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI app + CORS + routes
│   │   ├── api/
│   │   │   ├── routes/
│   │   │   │   ├── predict.py      # POST /predict, /predict/batch
│   │   │   │   ├── customers.py    # GET /customers/{id}/risk
│   │   │   │   └── revenue.py      # GET /revenue-at-risk
│   │   │   └── deps.py             # DB session + predictor injection
│   │   ├── core/config.py          # pydantic-settings
│   │   ├── db/
│   │   │   ├── models.py           # 5 SQLAlchemy ORM models
│   │   │   ├── session.py          # async engine
│   │   │   └── crud.py             # queries
│   │   ├── schemas/customer.py     # Pydantic request/response
│   │   ├── ml/
│   │   │   ├── train.py            # LogReg → XGBoost + SMOTE
│   │   │   ├── predict.py          # ChurnPredictor class
│   │   │   ├── preprocessing.py    # feature columns + encoders
│   │   │   ├── load_kaggle_data.py # Kaggle CSV → DB loader
│   │   │   └── revenue_at_risk.py  # differentiator formula
│   │   └── models/                 # xgb_model.pkl, encoders.pkl
│   ├── alembic/                    # migrations
│   ├── notebooks/
│   │   ├── 01_eda.ipynb            # exploratory data analysis
│   │   └── 02_evaluation_shap.ipynb # ROC-AUC, SHAP, revenue chart
│   ├── data/
│   │   ├── raw/                    # Kaggle Telco CSV
│   │   └── processed/features.csv  # training-ready CSV
│   ├── requirements.txt
│   └── .env
├── frontend/
│   ├── src/
│   │   ├── main.jsx
│   │   ├── App.jsx
│   │   ├── index.css               # SOTETEL brand tokens
│   │   ├── components/
│   │   │   ├── Navbar.jsx
│   │   │   ├── Footer.jsx
│   │   │   ├── StatsCard.jsx
│   │   │   ├── RevenueChart.jsx
│   │   │   └── RiskCard.jsx
│   │   ├── pages/
│   │   │   ├── Dashboard.jsx
│   │   │   └── CustomerSearch.jsx
│   │   └── services/api.js         # axios client
│   ├── index.html
│   ├── vite.config.js              # /api proxy → backend:8000
│   └── package.json
├── docs/
│   └── PROJECT_JOURNAL.md          # (this file)
├── docker-compose.yml
└── README.md
```

---

## 4. Database schema

Five tables in `sttl_project`:

| Table | Purpose |
|---|---|
| `customers` | Core customer record (segment, region, monthly_revenue) |
| `subscriptions` | Plan info (contract_type, monthly_fee, dates) |
| `usage_monthly` | Time-series usage stats |
| `churn_labels` | Observed churn outcomes over observation window |
| `predictions` | Model output (churn_probability, revenue_at_risk, model_version) |

`churn_labels` is kept separate from `customers` because churn is a labeled outcome over an observation window, not a static attribute — filtering on `observation_end` avoids training data leakage.

---

## 5. Timeline — what actually happened

### Week 1 — Environment + Schema
- Python 3.12 venv, PostgreSQL, FastAPI + ML packages installed
- Database `sttl_project` created
- 5-table schema executed
- Full folder architecture scaffolded from the design doc

### Week 1 — Data loading
- Downloaded Kaggle Telco Customer Churn CSV → `backend/data/raw/`
- Ran `python -m app.ml.load_kaggle_data --csv data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv`
- **Result**: 7,043 customers + subscriptions + churn labels loaded

**Problems hit and resolved:**
- `ModuleNotFoundError: pydantic_settings` — needed to install `pydantic-settings` (not `pydantic-settings` is separate from pydantic v2)
- `password authentication failed for user "postgres"` — `.env` had default password `postgres` but the actual local password was different; fixed by editing `.env` (never commit `.env`)
- Wrong venv path — real venv is at `Sotetel_project\venv`, not inside `Project\`

### Week 2 — EDA
Notebook `01_eda.ipynb` with 7 sections:
1. Basic info + fix `TotalCharges` nulls
2. Churn distribution (~26% churn — imbalanced)
3. Numerical features vs churn (histograms)
4. Churn rate per categorical feature
5. Correlation heatmap
6. Revenue-at-risk preview
7. Feature engineering + export to `data/processed/features.csv`

### Week 3 — Model training
- `python -m app.ml.train`
- **LogReg baseline**: 76.9% accuracy
- **XGBoost + SMOTE**: 76.8% accuracy
- Saved `xgb_model.pkl` + `encoders.pkl` to `app/models/`

**Problems hit:**
- `KeyError: 'plan_name'` — original CAT_COLS didn't match what notebook exported; fixed to `["contract_type", "internet_service", "payment_method"]`
- `SMOTE does not accept missing values` — added `.fillna(0)` before SMOTE

### Week 4 — Evaluation + SHAP
Notebook `02_evaluation_shap.ipynb`:
1. Classification report (precision, recall, F1 per class)
2. ROC-AUC curve
3. Confusion matrix
4. SHAP bar chart — global feature importance
5. SHAP beeswarm — direction of impact
6. SHAP waterfall — single customer explanation
7. **Revenue at risk by segment** — the differentiator chart

### Week 5 — FastAPI backend
Endpoints wired:
- `POST /predict` — single customer prediction, stores result in DB
- `POST /predict/batch` — stub for CSV upload
- `GET /customers/{id}/risk` — risk profile
- `GET /revenue-at-risk` — aggregated summary

**Fixes made:**
- `ChurnPredictor.predict_one` rewritten to build a 19-feature vector from ORM data (with sensible defaults for features the DB doesn't have, e.g. `SeniorCitizen`, `PhoneService`, etc.)
- `revenue.py` query rewritten to JOIN customers+predictions (async lazy loading doesn't work)
- `crud.get_customer` uses `selectinload(Customer.subscriptions)` for eager loading

### Week 6-7 — React frontend
- Vite React project structure created manually
- `npm install` — 130 packages
- Components: Navbar, Footer, StatsCard, RevenueChart, RiskCard
- Pages: Dashboard, CustomerSearch
- Vite proxy: `/api` → `http://localhost:8000` (avoids CORS issues)

### Final — SOTETEL corporate rebrand
- Poppins font from Google Fonts
- CSS variables for brand colors:
  - Primary: `#003D7A` (deep blue)
  - Accent: `#F7941D` (orange)
- Top bar with contact info + FR/EN toggle
- Hero sections with blue gradient + orange tag pills
- Stats cards with orange top border + hover lift
- Footer with 4 columns matching sotetel.tn layout
- Brand: "SOTETEL · Smart Enabler"

---

## 6. API endpoints reference

Base URL: `http://localhost:8000`
Swagger UI: `http://localhost:8000/docs`

| Method | Path | Body / Params | Response |
|---|---|---|---|
| POST | `/predict` | `{customer_id: uuid}` | `{churn_probability, revenue_at_risk, model_version, predicted_at}` |
| POST | `/predict/batch` | CSV upload | (stub — not implemented) |
| GET | `/customers/{id}/risk` | path param | `{segment, region, monthly_revenue, churn_probability, revenue_at_risk}` |
| GET | `/revenue-at-risk` | — | `{total_revenue_at_risk, by_segment, high_risk_customer_count}` |
| GET | `/health` | — | `{status: "ok"}` |

---

## 7. How to run the project

### Terminal 1 — Backend

```powershell
& "C:\Users\yassi\Desktop\Sotetel_project\venv\Scripts\Activate.ps1"
cd C:\Users\yassi\Desktop\Sotetel_project\Project\backend
uvicorn app.main:app --reload
```

### Terminal 2 — Frontend

```powershell
cd C:\Users\yassi\Desktop\Sotetel_project\Project\frontend
npm run dev
```

### URLs

| App | URL |
|---|---|
| Dashboard | http://localhost:5173 |
| Customer Search | http://localhost:5173/customer |
| Swagger docs | http://localhost:8000/docs |

### Data pipeline (one-time setup)

```powershell
# 1. Load Kaggle data into DB
python -m app.ml.load_kaggle_data --csv data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv

# 2. Run notebooks/01_eda.ipynb to export features.csv

# 3. Train model
python -m app.ml.train

# 4. (Optional) Run notebooks/02_evaluation_shap.ipynb for ROC/SHAP charts
```

---

## 8. Model metrics (final)

| Metric | Value |
|---|---|
| Baseline (LogReg) accuracy | 76.9% |
| XGBoost accuracy | 76.8% |
| ROC-AUC | ~0.83 (from notebook 02) |
| Class imbalance handled | SMOTE oversampling on training set |
| Features used | 19 (numerical + label-encoded categorical) |

Accuracy alone is misleading with imbalanced data — the ROC-AUC + precision/recall breakdown from notebook 02 is what matters.

---

## 9. Key design decisions (for the report)

- **Revenue at Risk formula** is the project's differentiator vs a generic Kaggle churn model. It converts raw ML output into a business KPI (TND at risk per segment).
- **SHAP** provides per-prediction explanations — critical for stakeholder trust vs a black-box model.
- **`churn_labels` separate table** avoids training data leakage (observation window filtering).
- **Async SQLAlchemy** — chosen for FastAPI compatibility and future scalability.
- **Vite proxy** — `/api` → `localhost:8000` avoids configuring CORS during dev.
- **Kaggle Telco as prototype** — pipeline works today, swap for real SOTETEL data by rewriting `load_kaggle_data.py` without touching the model or API.

---

## 10. Remaining work

- [ ] Implement `POST /predict/batch` CSV upload for scoring all 7,043 customers at once
- [ ] Confirm SOTETEL's real customer data availability + swap loader
- [ ] Add authentication (JWT) if the dashboard goes beyond internal demo
- [ ] Write final report (Week 8) — emphasize revenue-at-risk differentiator
- [ ] Optional: dockerize with the existing `docker-compose.yml`
- [ ] Optional: retrain with tuned XGBoost hyperparameters (target ROC-AUC > 0.85)

---

## 11. Files worth showing the supervisor

| File | What it demonstrates |
|---|---|
| `notebooks/02_evaluation_shap.ipynb` | ROC curve + SHAP explainability |
| `backend/app/ml/revenue_at_risk.py` | The differentiator formula |
| `frontend` dashboard (screenshots) | End-to-end platform working |
| `docs/PROJECT_JOURNAL.md` | This file — full project history |
