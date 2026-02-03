import uuid
from dataclasses import dataclass
from typing import Any, Dict


@dataclass(frozen=True)
class DomainEvent:
    name: str
    payload: Dict[str, Any]
    correlation_id: uuid.UUID
