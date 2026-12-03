import pickle
from pathlib import Path

import pandas as pd

from app.core.config import settings

FEATURE_COLS = [
    "tenure", "monthly_fee", "total_charges", "SeniorCitizen",
    "gender", "Partner", "Dependents", "PhoneService", "MultipleLines",
    "OnlineSecurity", "OnlineBackup", "DeviceProtection", "TechSupport",
    "StreamingTV", "StreamingMovies", "PaperlessBilling",
    "internet_service", "contract_type", "payment_method",
]

CAT_COLS = ["contract_type", "internet_service", "payment_method"]


def build_feature_df(raw: dict) -> pd.DataFrame:
    return pd.DataFrame([raw])[FEATURE_COLS]


def load_encoders() -> dict:
    path = Path(settings.ENCODERS_PATH)
    if not path.exists():
        raise FileNotFoundError(f"Encoders not found at {path}. Run train.py first.")
    with open(path, "rb") as f:
        return pickle.load(f)


def apply_encoders(df: pd.DataFrame, encoders: dict) -> pd.DataFrame:
    for col, enc in encoders.items():
        if col in df.columns:
            df[col] = enc.transform(df[[col]].fillna("unknown"))
    return df
