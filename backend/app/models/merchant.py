from datetime import datetime

from sqlalchemy import DateTime, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


#This is a merchant class that is used to represent a merchant in the system
class Merchant(Base):
    __tablename__ = "merchants"

    id: Mapped[int] = mapped_column(primary_key=True)
    #Name as it appears on the transaction, like "NETFLIX.COM"
    raw_name: Mapped[str] = mapped_column(unique=True)
    #Clean name shared by every version of the same merchant
    normalized_name: Mapped[str | None]
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
