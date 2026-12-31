import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import PlaidItem


#Gets a user's bank IDs, which keep each user's data separate
#Finds the logged-in user's Plaid items
async def plaid_item_ids_for_user(db: AsyncSession, user_id: uuid.UUID) -> list[int]:
    result = await db.execute(select(PlaidItem.id).where(PlaidItem.user_id == user_id))
    return list(result.scalars().all())
