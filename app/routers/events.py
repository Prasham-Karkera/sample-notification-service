from __future__ import annotations

from typing import Annotated
import structlog
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas.event import InboundEvent
from app.services.notification_service import NotificationService

logger = structlog.get_logger(__name__)
router = APIRouter(prefix="/v1/events")

def _get_svc(db: Annotated[AsyncSession, Depends(get_db)]) -> NotificationService:
    return NotificationService(db)

@router.post(
    "",
    status_code=status.HTTP_202_ACCEPTED,
    summary="Receive event from other services",
    description="Standard event sink for the FleetBite ecosystem.",
    operation_id="receive_event",
    tags=["Events"],
)
async def receive_event(
    event: InboundEvent,
    svc: Annotated[NotificationService, Depends(_get_svc)],
) -> dict[str, str]:
    # We use 202 Accepted because processing might happen in background in a real system
    await svc.handle_event(event)
    return {"status": "accepted"}
