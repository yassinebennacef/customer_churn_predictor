"""
Training script — run standalone, not through FastAPI.
Usage: python -m app.ml.train
"""
import pickle
from pathlib import Path

import pandas as pd
from imblearn.over_sampling import SMOTE
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from xgboost import XGBClassifier

DATA_PATH = Path("data/processed/features.csv")
MODEL_OUT = Path("app/models/xgb_model.pkl")
ENCODERS_OUT = Path("app/models/encoders.pkl")

CAT_COLS = ["contract_type", "internet_service", "payment_method"]
TARGET = "churned"


def train():
    df = pd.read_csv(DATA_PATH)

    encoders = {}
    for col in CAT_COLS:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col].fillna("unknown"))
        encoders[col] = le

    feature_cols = [c for c in df.columns if c != TARGET]
    X = df[feature_cols].fillna(0)
    y = df[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    X_train_res, y_train_res = SMOTE(random_state=42).fit_resample(X_train, y_train)

    # Baseline
    lr = LogisticRegression(max_iter=1000)
    lr.fit(X_train_res, y_train_res)
    print(f"LogReg accuracy: {lr.score(X_test, y_test):.4f}")

    # Best model
    xgb = XGBClassifier(n_estimators=200, max_depth=6, learning_rate=0.05, use_label_encoder=False, eval_metric="logloss")
    xgb.fit(X_train_res, y_train_res)
    print(f"XGBoost accuracy: {xgb.score(X_test, y_test):.4f}")

    MODEL_OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(MODEL_OUT, "wb") as f:
        pickle.dump(xgb, f)
    with open(ENCODERS_OUT, "wb") as f:
        pickle.dump(encoders, f)

    print(f"Model saved to {MODEL_OUT}")
    print(f"Encoders saved to {ENCODERS_OUT}")


if __name__ == "__main__":
    train()
