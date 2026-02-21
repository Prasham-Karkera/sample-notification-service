from __future__ import annotations

import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


EventType = Literal[
    "ORDER_CREATED",
    "ORDER_CONFIRMED",
    "ORDER_PREPARING",
    "ORDER_OUT_FOR_DELIVERY",
    "ORDER_DELIVERED",
    "ORDER_CANCELLED",
    "STOCK_LOW",
    "USER_REGISTERED",
    "USER_DEACTIVATED",
]


class EventPayload(BaseModel):
    """Generic key-value payload. Different event types have different payload shapes."""
    model_config = {"extra": "allow"}


class InboundEvent(BaseModel):
    """Standard event envelope received from other services."""
    event_type: EventType = Field(..., description="Type of event")
    source: str = Field(..., description="Originating service name", example="order-service")
    payload: dict[str, str] = Field(..., description="Event-specific payload data")
    idempotency_key: str | None = Field(
        default=None,
        description="Optional idempotency key to prevent duplicate processing",
    )


class NotificationLogResponse(BaseModel):
    model_config = {"from_attributes": True}
    id: uuid.UUID
    event_type: str
    source: str
    channel: str
    recipient: str
    status: str
    created_at: datetime
