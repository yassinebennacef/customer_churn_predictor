import uuid
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Customer, Prediction


async def get_customer(db: AsyncSession, customer_id: uuid.UUID) -> Customer | None:
    result = await db.execute(
        select(Customer)
        .options(selectinload(Customer.subscriptions))
        .where(Customer.customer_id == customer_id)
    )
    return result.scalar_one_or_none()


async def get_latest_prediction(db: AsyncSession, customer_id: uuid.UUID) -> Prediction | None:
    result = await db.execute(
        select(Prediction)
        .where(Prediction.customer_id == customer_id)
        .order_by(Prediction.predicted_at.desc())
        .limit(1)
    )
    return result.scalar_one_or_none()


async def save_prediction(db: AsyncSession, prediction: Prediction) -> Prediction:
    db.add(prediction)
    await db.commit()
    await db.refresh(prediction)
    return prediction


async def get_revenue_summary(db: AsyncSession) -> dict:
    result = await db.execute(
        select(
            Customer.segment,
            Prediction.churn_probability,
            Prediction.revenue_at_risk,
        )
        .join(Prediction, Prediction.customer_id == Customer.customer_id)
    )
    rows = result.all()
    return rows
