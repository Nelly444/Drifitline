from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import Boolean, Date, DateTime, Float, ForeignKey, Numeric, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


#This is a single charge from a linked bank
class Transaction(Base):
    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(primary_key=True)
    plaid_transaction_id: Mapped[str] = mapped_column(unique=True)
    merchant_id: Mapped[int] = mapped_column(ForeignKey("merchants.id"))
    #Empty when the charge isn't part of a subscription
    subscription_id: Mapped[int | None] = mapped_column(ForeignKey("subscriptions.id")) # This is the ID of the subscription associated with the transaction
    plaid_item_id: Mapped[int] = mapped_column(ForeignKey("plaid_items.id"), index=True)
    amount: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    posted_date: Mapped[date] = mapped_column(Date)
    expected_amount: Mapped[Decimal | None] = mapped_column(Numeric(12, 2))
    deviation_pct: Mapped[float | None] = mapped_column(Float)
    #True when the price is unusually far from the forecast
    is_drift: Mapped[bool] = mapped_column(Boolean, default=False, server_default="false")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
