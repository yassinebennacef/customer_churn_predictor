from decimal import Decimal
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db_session
from app.db.crud import get_revenue_summary
from app.schemas.customer import RevenueAtRiskSummary

router = APIRouter()

HIGH_RISK_THRESHOLD = 0.5


@router.get("/revenue-at-risk", response_model=RevenueAtRiskSummary)
async def revenue_at_risk(db: AsyncSession = Depends(get_db_session)):
    rows = await get_revenue_summary(db)

    total = Decimal("0")
    by_segment: dict[str, Decimal] = {}
    high_risk_count = 0

    for segment, churn_prob, rar in rows:
        total += rar
        seg = segment or "unknown"
        by_segment[seg] = by_segment.get(seg, Decimal("0")) + rar
        if float(churn_prob) >= HIGH_RISK_THRESHOLD:
            high_risk_count += 1

    return RevenueAtRiskSummary(
        total_revenue_at_risk=total,
        by_segment=by_segment,
        high_risk_customer_count=high_risk_count,
    )
