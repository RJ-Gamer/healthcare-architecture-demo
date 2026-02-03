import uuid

from django.conf import settings
from django.db import models


class ApprovalStatus(models.TextChoices):
    PENDING = "PENDING", "Pending"
    APPROVED = "APPROVED", "Approved"
    REJECTED = "REJECTED", "Rejected"


class DecisionStatus(models.TextChoices):
    APPROVED = "APPROVED", "Approved"
    REJECTED = "REJECTED", "Rejected"


class ApprovalRequest(models.Model):
    """
    Represents a request that must be approved before taking effect.
    """

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    requester = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="approval_requests",
    )
    target_type = models.CharField(max_length=255)
    target_id = models.CharField(max_length=255)
    action = models.CharField(max_length=255)
    status = models.CharField(
        max_length=255,
        choices=ApprovalStatus.choices,
        default=ApprovalStatus.PENDING,
        db_index=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    decided_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

        indexes = [
            models.Index(fields=["target_type", "target_id"]),
            models.Index(fields=["status"]),
        ]

    def __str__(self):
        return f"{self.action} [{self.status}]"


class ApprovalDecision(models.Model):
    """
    Represents a decision made on an approval request.
    """

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    approval_request = models.ForeignKey(
        ApprovalRequest,
        on_delete=models.PROTECT,
        related_name="decisions",
    )
    decided_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
    )
    decided_at = models.DateTimeField(auto_now_add=True)
    decision = models.CharField(
        max_length=255,
        choices=DecisionStatus.choices,
    )
    reason = models.TextField()

    class Meta:
        ordering = ["-decided_at"]

    def __str__(self):
        return f"{self.decision} [{self.decided_by}]"

    def save(self, *args, **kwargs):
        if self.pk:
            raise RuntimeError("Approval decision cannot be updated.")
        super().save(*args, **kwargs)
