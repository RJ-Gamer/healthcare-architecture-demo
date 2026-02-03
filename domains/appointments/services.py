from core.approvals.models import ApprovalRequest

from .models import Appointment


def request_appointment(*, actor, patient, scheduled_at) -> Appointment:
    raise NotImplementedError()


def approve_appointment(
    *,
    actor,
    appointment: Appointment,
    approval_request: ApprovalRequest,
    reason: str = "",
):
    raise NotImplementedError()


def reject_appointment(
    *,
    actor,
    appointment: Appointment,
    approval_request: ApprovalRequest,
    reason: str = "",
):
    raise NotImplementedError()


def cancel_appointment(*, actor, appointment: Appointment, reason: str = ""):
    raise NotImplementedError()
