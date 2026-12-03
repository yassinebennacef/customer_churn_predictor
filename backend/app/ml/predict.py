import pickle
from datetime import date
from pathlib import Path

from app.core.config import settings
from app.ml.preprocessing import build_feature_df, load_encoders, apply_encoders

MODEL_VERSION = "xgb-v1"


class ChurnPredictor:
    def __init__(self):
        model_path = Path(settings.MODEL_PATH)
        if not model_path.exists():
            raise FileNotFoundError(f"Model not found at {model_path}. Run train.py first.")
        with open(model_path, "rb") as f:
            self._model = pickle.load(f)
        self._encoders = load_encoders()
        self.model_version = MODEL_VERSION

    def predict_one(self, customer) -> float:
        tenure = max(0, (date.today() - customer.signup_date).days // 30)
        sub = customer.subscriptions[-1] if customer.subscriptions else None
        monthly_fee = float(sub.monthly_fee) if sub else float(customer.monthly_revenue)
        contract_type = sub.contract_type if sub else "monthly"
        contract_label = "Month-to-month" if contract_type == "monthly" else "One year"

        raw = {
            "tenure": tenure,
            "monthly_fee": monthly_fee,
            "total_charges": monthly_fee * tenure,
            "SeniorCitizen": 0,
            "gender": 0,
            "Partner": 0,
            "Dependents": 0,
            "PhoneService": 1,
            "MultipleLines": 0,
            "OnlineSecurity": 0,
            "OnlineBackup": 0,
            "DeviceProtection": 0,
            "TechSupport": 0,
            "StreamingTV": 0,
            "StreamingMovies": 0,
            "PaperlessBilling": 1,
            "internet_service": "Fiber optic",
            "contract_type": contract_label,
            "payment_method": "Electronic check",
        }

        df = build_feature_df(raw)
        df = apply_encoders(df, self._encoders)
        df = df.fillna(0)
        prob = float(self._model.predict_proba(df)[0, 1])
        return round(prob, 4)
