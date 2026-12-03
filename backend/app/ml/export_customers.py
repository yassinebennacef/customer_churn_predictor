"""
Export every customer's UUID with a few fields and the latest prediction to customers_export.csv.
Usage (from Project/backend): python -m app.ml.export_customers
"""
import asyncio
import csv
from pathlib import Path

from sqlalchemy import select, func

from app.db.models import Customer, Prediction
from app.db.session import AsyncSessionLocal

OUT = Path("customers_export.csv")


async def main():
    async with AsyncSessionLocal() as db:
        latest = (
            select(Prediction.customer_id, func.max(Prediction.predicted_at).label("at"))
            .group_by(Prediction.customer_id).subquery()
        )
        rows = (await db.execute(
            select(Customer.customer_id, Customer.external_ref, Customer.segment, Customer.monthly_revenue,
                   Prediction.churn_probability, Prediction.revenue_at_risk)
            .outerjoin(latest, latest.c.customer_id == Customer.customer_id)
            .outerjoin(Prediction, (Prediction.customer_id == latest.c.customer_id) & (Prediction.predicted_at == latest.c.at))
            .order_by(Customer.external_ref)
        )).all()
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["customer_id", "external_ref", "segment", "monthly_revenue", "churn_probability", "revenue_at_risk"])
        w.writerows(rows)
    print(f"Wrote {len(rows)} customers to {OUT.resolve()}")


if __name__ == "__main__":
    asyncio.run(main())
