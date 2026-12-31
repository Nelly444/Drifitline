import logging

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from sqlalchemy import select

#Imports from other modules
from app.db import async_session
from app.models import PlaidItem
from app.services.pipeline import run_pipeline
from app.ws.manager import manager

logger = logging.getLogger(__name__)

POLL_INTERVAL_SECONDS = 20 #Polling interval


#Runs the pipeline for every linked bank and sends alerts to its owner
async def scheduled_pipeline_run() -> None:
    async with async_session() as db:  #Create a new database session
        try:
            result = await db.execute(select(PlaidItem)) #Fetch all plaid items
            plaid_items = result.scalars().all() #Get all plaid items

        #One bank failing shouldn't stop the others
        except Exception:
            logger.exception("Scheduled pipeline run failed to load plaid items")
            return

        #Run the pipeline for each plaid item
        for plaid_item in plaid_items:
            try:
                pipeline_result = await run_pipeline(db, plaid_item) #Run the pipeline for the plaid item
                for alert in pipeline_result["alerts"]:
                    await manager.broadcast_to_user(plaid_item.user_id, {"type": "new_alert", "transaction": alert}) #Send alert to user
            except Exception:
                logger.exception("Pipeline run failed for plaid_item_id=%s", plaid_item.id)
                await db.rollback() #Rollback the transaction

# Create the scheduler
def create_scheduler() -> AsyncIOScheduler:
    scheduler = AsyncIOScheduler()
    scheduler.add_job(scheduled_pipeline_run, "interval", seconds=POLL_INTERVAL_SECONDS)
    return scheduler
