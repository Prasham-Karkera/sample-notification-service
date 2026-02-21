from __future__ import annotations

import structlog

logger = structlog.get_logger(__name__)

class EmailHandler:
    async def send(self, recipient: str, subject: str, body: str) -> bool:
        logger.info("simulating_email_sent", recipient=recipient, subject=subject)
        return True

class SMSHandler:
    async def send(self, phone: str, message: str) -> bool:
        logger.info("simulating_sms_sent", phone=phone, message=message)
        return True
