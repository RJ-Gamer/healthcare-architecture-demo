import uuid
from typing import Optional

from django.contrib.auth import get_user_model

from core.audit.models import AuditEvent

User = get_user_model()


def emit_audit_event(
    *,
    actor: Optional[User],
    action: str,
    target_type: str,
    target_id: str,
    metadata: Optional[dict] = None,
    correlation_id: Optional[uuid.UUID] = None
) -> AuditEvent:
    raise NotImplementedError()
