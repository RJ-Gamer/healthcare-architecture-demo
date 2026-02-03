import uuid

from django.conf import settings
from django.db import models
from django.utils import timezone


class MedicalRecord(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    patient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="medical_records",
    )
    data = models.JSONField()
    version = models.PositiveBigIntegerField()
    supersedes = models.ForeignKey(
        "self",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="superseded_by",
    )
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-created_at"]
        unique_together = ("patient", "version")

    def save(self, *args, **kwargs):
        if self.pk:
            raise RuntimeError("Medical records are immutable.")
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"Record v{self.version} for {self.patient}"
