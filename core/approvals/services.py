from .models import ApprovalRequest


def approve_request(*, approval: ApprovalRequest, actor, reason: str = ""):
    raise NotImplementedError()


def reject_request(*, approval: ApprovalRequest, actor, reason: str = ""):
    raise NotImplementedError()
