from __future__ import annotations

import structlog
from sqlalchemy.ext.asyncio import AsyncSession

from app.handlers.dispatch import EmailHandler, SMSHandler
from app.models.notification import NotificationLog
from app.schemas.event import InboundEvent

logger = structlog.get_logger(__name__)

class NotificationService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._email_handler = EmailHandler()
        self._sms_handler = SMSHandler()

    async def handle_event(self, event: InboundEvent) -> None:
        """Processes an inbound event and triggers appropriate notifications."""
        logger.info("processing_event", event_type=event.event_type, source=event.source)
        
        # Simple routing logic based on event type
        if event.event_type == "ORDER_CREATED":
            await self._email_handler.send(
                recipient=event.payload.get("user_id", "unknown"),
                subject="FleetBite: Order Received!",
                body=f"Order {event.payload.get('order_id')} is being processed."
            )
            # Log it
            log = NotificationLog(
                event_type=event.event_type,
                source=event.source,
                channel="email",
                recipient=event.payload.get("user_id", "unknown"),
                content="Order received confirmation email"
            )
            self._db.add(log)
            await self._db.commit()

        elif event.event_type == "ORDER_OUT_FOR_DELIVERY":
            await self._sms_handler.send(
                phone="customer-phone-lookup-needed",
                message=f"Your FleetBite order {event.payload.get('order_id')} is on the way!"
            )
            log = NotificationLog(
                event_type=event.event_type,
                source=event.source,
                channel="sms",
                recipient="customer-phone",
                content="Order out for delivery SMS"
            )
            self._db.add(log)
            await self._db.commit()

        logger.info("event_processed", event_type=event.event_type)
