import uuid
from decimal import Decimal
from datetime import datetime

from pydantic import BaseModel, Field


class PredictRequest(BaseModel):
    customer_id: uuid.UUID


class PredictResponse(BaseModel):
    customer_id: uuid.UUID
    churn_probability: float = Field(ge=0.0, le=1.0)
    revenue_at_risk: Decimal
    model_version: str
    predicted_at: datetime


class CustomerRiskResponse(BaseModel):
    customer_id: uuid.UUID
    segment: str | None
    region: str | None
    monthly_revenue: Decimal
    churn_probability: float | None
    revenue_at_risk: Decimal | None


class RevenueAtRiskSummary(BaseModel):
    total_revenue_at_risk: Decimal
    by_segment: dict[str, Decimal]
    high_risk_customer_count: int
