import uuid
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import (
    UUID, Boolean, CheckConstraint, Date, ForeignKey,
    Integer, Numeric, String, TIMESTAMP, UniqueConstraint,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Customer(Base):
    __tablename__ = "customers"

    customer_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    external_ref: Mapped[str | None] = mapped_column(String(50), unique=True)
    signup_date: Mapped[date] = mapped_column(Date, nullable=False)
    segment: Mapped[str | None] = mapped_column(String(50))
    region: Mapped[str | None] = mapped_column(String(50))
    monthly_revenue: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    created_at: Mapped[datetime] = mapped_column(TIMESTAMP(timezone=True), default=datetime.utcnow)

    subscriptions: Mapped[list["Subscription"]] = relationship(back_populates="customer")
    usage_records: Mapped[list["UsageMonthly"]] = relationship(back_populates="customer")
    churn_label: Mapped["ChurnLabel | None"] = relationship(back_populates="customer")
    predictions: Mapped[list["Prediction"]] = relationship(back_populates="customer")


class Subscription(Base):
    __tablename__ = "subscriptions"

    subscription_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    customer_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("customers.customer_id", ondelete="CASCADE"), nullable=False)
    plan_name: Mapped[str] = mapped_column(String(50), nullable=False)
    contract_type: Mapped[str | None] = mapped_column(String(20))
    start_date: Mapped[date] = mapped_column(Date, nullable=False)
    end_date: Mapped[date | None] = mapped_column(Date)
    status: Mapped[str] = mapped_column(String(20), default="active")
    monthly_fee: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)

    customer: Mapped["Customer"] = relationship(back_populates="subscriptions")

    __table_args__ = (
        CheckConstraint("contract_type IN ('monthly','annual')", name="ck_contract_type"),
        CheckConstraint("status IN ('active','cancelled')", name="ck_subscription_status"),
    )


class UsageMonthly(Base):
    __tablename__ = "usage_monthly"

    usage_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    customer_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("customers.customer_id", ondelete="CASCADE"), nullable=False)
    period: Mapped[date] = mapped_column(Date, nullable=False)
    support_tickets: Mapped[int] = mapped_column(Integer, default=0)
    last_activity_date: Mapped[date | None] = mapped_column(Date)
    usage_volume: Mapped[Decimal | None] = mapped_column(Numeric(12, 2))

    customer: Mapped["Customer"] = relationship(back_populates="usage_records")

    __table_args__ = (UniqueConstraint("customer_id", "period", name="uq_usage_customer_period"),)


class ChurnLabel(Base):
    __tablename__ = "churn_labels"

    customer_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("customers.customer_id", ondelete="CASCADE"), primary_key=True)
    churned: Mapped[bool] = mapped_column(Boolean, nullable=False)
    churn_date: Mapped[date | None] = mapped_column(Date)
    observation_start: Mapped[date] = mapped_column(Date, nullable=False)
    observation_end: Mapped[date] = mapped_column(Date, nullable=False)

    customer: Mapped["Customer"] = relationship(back_populates="churn_label")


class Prediction(Base):
    __tablename__ = "predictions"

    prediction_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    customer_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("customers.customer_id", ondelete="CASCADE"), nullable=False)
    churn_probability: Mapped[Decimal] = mapped_column(Numeric(5, 4), nullable=False)
    revenue_at_risk: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    model_version: Mapped[str] = mapped_column(String(30), nullable=False)
    predicted_at: Mapped[datetime] = mapped_column(TIMESTAMP(timezone=True), default=datetime.utcnow)

    customer: Mapped["Customer"] = relationship(back_populates="predictions")
