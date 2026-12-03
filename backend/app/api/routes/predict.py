import uuid
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db_session, get_predictor
from app.db import crud
from app.db.models import Prediction
from app.ml.predict import ChurnPredictor
from app.ml.revenue_at_risk import compute_revenue_at_risk
from app.schemas.customer import PredictRequest, PredictResponse

router = APIRouter()


@router.post("", response_model=PredictResponse)
async def predict_single(
    body: PredictRequest,
    db: AsyncSession = Depends(get_db_session),
    predictor: ChurnPredictor = Depends(get_predictor),
):
    customer = await crud.get_customer(db, body.customer_id)
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")

    prob = predictor.predict_one(customer)
    rar = compute_revenue_at_risk(prob, float(customer.monthly_revenue))

    record = Prediction(
        customer_id=customer.customer_id,
        churn_probability=prob,
        revenue_at_risk=rar,
        model_version=predictor.model_version,
        predicted_at=datetime.utcnow(),
    )
    saved = await crud.save_prediction(db, record)
    return PredictResponse(
        customer_id=saved.customer_id,
        churn_probability=float(saved.churn_probability),
        revenue_at_risk=saved.revenue_at_risk,
        model_version=saved.model_version,
        predicted_at=saved.predicted_at,
    )


@router.post("/batch")
async def predict_batch(
    file: UploadFile = File(...),
    predictor: ChurnPredictor = Depends(get_predictor),
):
    # TODO: parse CSV, run batch inference, return list of PredictResponse
    return {"detail": "batch endpoint — not yet implemented"}
