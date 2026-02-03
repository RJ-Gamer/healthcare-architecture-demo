import uuid

from django.conf import settings
from django.db import models


class AuditEvent(models.Model):
    """
    Append-Only model to log audit events in the system.
    """

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, null=True, blank=True
    )
    action = models.CharField(max_length=255)
    target_type = models.CharField(max_length=255)
    target_id = models.CharField(max_length=255)
    metadata = models.JSONField(blank=True, default=dict)
    correlation_id = models.UUIDField(default=uuid.uuid4, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("created_at",)
        indexes = [
            models.Index(fields=["action"]),
            models.Index(fields=["target_type", "target_id"]),
        ]

    def __str__(self):
        return f"{self.action} on {self.target_type}:{self.target_id}"

    def save(self, *args, **kwargs):
        # Prevent updates to existing records
        if self.pk:
            raise ValueError(
                "AuditEvent records are append-only and cannot be modified."
            )
        super().save(*args, **kwargs)
