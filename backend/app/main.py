from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import predict, customers, revenue
from app.core.config import settings

app = FastAPI(title="Churn Prediction API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(predict.router, prefix="/predict", tags=["predict"])
app.include_router(customers.router, prefix="/customers", tags=["customers"])
app.include_router(revenue.router, tags=["revenue"])


@app.get("/health")
async def health():
    return {"status": "ok"}
