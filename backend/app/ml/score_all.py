"""
Score every customer that has no prediction yet, with the same logic as POST /predict
(ChurnPredictor.predict_one + compute_revenue_at_risk). Existing predictions are kept,
so the dashboard (which sums all prediction rows) never counts a customer twice.
Usage (from Project/backend): python -m app.ml.score_all
"""
import asyncio
from datetime import datetime

from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.db.models import Customer, Prediction
from app.db.session import AsyncSessionLocal
from app.ml.predict import ChurnPredictor
from app.ml.revenue_at_risk import compute_revenue_at_risk

BATCH = 500


async def main():
    predictor = ChurnPredictor()
    async with AsyncSessionLocal() as db:
        scored = set((await db.execute(select(Prediction.customer_id).distinct())).scalars().all())
        customers = (await db.execute(
            select(Customer).options(selectinload(Customer.subscriptions))
        )).scalars().all()
        todo = [c for c in customers if c.customer_id not in scored]
        print(f"{len(customers)} customers, {len(scored)} already scored, {len(todo)} to score")

        high, total = 0, 0.0
        for i, c in enumerate(todo, 1):
            prob = predictor.predict_one(c)
            rar = compute_revenue_at_risk(prob, float(c.monthly_revenue))
            db.add(Prediction(customer_id=c.customer_id, churn_probability=prob, revenue_at_risk=rar,
                              model_version=predictor.model_version, predicted_at=datetime.utcnow()))
            high += prob >= 0.5
            total += float(rar)
            if i % BATCH == 0 or i == len(todo):
                await db.commit()
                print(f"  {i}/{len(todo)} saved")
        print(f"Done. New revenue at risk: {total:,.2f}; new high-risk customers (p >= 0.5): {high}")


if __name__ == "__main__":
    asyncio.run(main())
