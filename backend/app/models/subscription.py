from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import Date, DateTime, ForeignKey, Numeric, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


#This is a recurring charge found in a linked bank
class Subscription(Base):
    __tablename__ = "subscriptions"
    #Prevents duplicate subscriptions for the same bank and merchant
    __table_args__ = (UniqueConstraint("plaid_item_id", "merchant_id", name="uq_subscriptions_plaid_item_merchant"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    merchant_id: Mapped[int] = mapped_column(ForeignKey("merchants.id"))
    plaid_item_id: Mapped[int] = mapped_column(ForeignKey("plaid_items.id"), index=True)
    forecast_amount: Mapped[Decimal | None] = mapped_column(Numeric(12, 2))
    forecast_date: Mapped[date | None] = mapped_column(Date)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
