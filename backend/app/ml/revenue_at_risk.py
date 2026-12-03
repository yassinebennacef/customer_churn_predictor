from decimal import Decimal


def compute_revenue_at_risk(churn_probability: float, monthly_revenue: float) -> Decimal:
    """churn_probability × monthly_revenue — the project's core differentiator."""
    return Decimal(str(round(churn_probability * monthly_revenue, 2)))


def aggregate_by_segment(predictions: list[dict]) -> dict[str, Decimal]:
    result: dict[str, Decimal] = {}
    for p in predictions:
        seg = p.get("segment") or "unknown"
        rar = compute_revenue_at_risk(p["churn_probability"], p["monthly_revenue"])
        result[seg] = result.get(seg, Decimal("0")) + rar
    return result
