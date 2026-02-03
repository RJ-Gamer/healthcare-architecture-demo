from core.approvals.models import ApprovalRequest


def request_record_update(*, actor, patient, new_data: dict) -> ApprovalRequest:
    raise NotImplementedError()


def apply_record_update(*, actor, approval: ApprovalRequest, new_data: dict):
    raise NotImplementedError()
