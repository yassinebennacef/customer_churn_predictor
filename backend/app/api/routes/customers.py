import uuid
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db_session
from app.db import crud
from app.schemas.customer import CustomerRiskResponse

router = APIRouter()


@router.get("/{customer_id}/risk", response_model=CustomerRiskResponse)
async def get_customer_risk(
    customer_id: uuid.UUID,
    db: AsyncSession = Depends(get_db_session),
):
    customer = await crud.get_customer(db, customer_id)
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")

    latest = await crud.get_latest_prediction(db, customer_id)
    return CustomerRiskResponse(
        customer_id=customer.customer_id,
        segment=customer.segment,
        region=customer.region,
        monthly_revenue=customer.monthly_revenue,
        churn_probability=float(latest.churn_probability) if latest else None,
        revenue_at_risk=latest.revenue_at_risk if latest else None,
    )
