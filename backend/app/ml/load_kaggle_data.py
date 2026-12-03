"""
Loads Kaggle Telco Churn CSV into the sttl_project database.
Usage: python -m app.ml.load_kaggle_data --csv data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv
"""
import argparse
import asyncio
import uuid
from datetime import date, timedelta
from pathlib import Path

import pandas as pd
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import AsyncSessionLocal
from app.db.models import Customer, Subscription, ChurnLabel


SEGMENT_MAP = {"Month-to-month": "residential", "One year": "business", "Two year": "enterprise"}


async def load(csv_path: Path):
    df = pd.read_csv(csv_path)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0.0)

    async with AsyncSessionLocal() as db:
        for _, row in df.iterrows():
            cid = uuid.uuid4()
            tenure = int(row.get("tenure", 0))
            signup = date.today() - timedelta(days=tenure * 30)
            monthly_rev = float(row.get("MonthlyCharges", 0.0))

            customer = Customer(
                customer_id=cid,
                external_ref=str(row["customerID"]),
                signup_date=signup,
                segment=SEGMENT_MAP.get(row.get("Contract", ""), "residential"),
                region="TN",
                monthly_revenue=monthly_rev,
            )
            db.add(customer)

            sub = Subscription(
                customer_id=cid,
                plan_name=row.get("InternetService", "unknown"),
                contract_type="monthly" if row.get("Contract") == "Month-to-month" else "annual",
                start_date=signup,
                status="cancelled" if row.get("Churn") == "Yes" else "active",
                monthly_fee=monthly_rev,
            )
            db.add(sub)

            label = ChurnLabel(
                customer_id=cid,
                churned=row.get("Churn") == "Yes",
                churn_date=date.today() if row.get("Churn") == "Yes" else None,
                observation_start=signup,
                observation_end=date.today(),
            )
            db.add(label)

        await db.commit()
        print(f"Loaded {len(df)} customers.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", required=True)
    args = parser.parse_args()
    asyncio.run(load(Path(args.csv)))
