import logging

from core.observability.events import DomainEvent

logger = logging.getLogger("domain_events")


def emit_event(event: DomainEvent):
    logger.info(
        "domain_event",
        extra={
            "event": event.name,
            "payload": event.payload,
            "correlation_id": event.correlation_id,
        },
    )
