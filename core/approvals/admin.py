from django.contrib import admin
from django.http import HttpRequest

from .models import ApprovalDecision, ApprovalRequest


@admin.register(ApprovalRequest)
class ApprovalRequestAdmin(admin.ModelAdmin):
    list_display = (
        "target_type",
        "target_id",
        "action",
        "status",
        "created_at",
    )
    readonly_fields = [field.name for field in ApprovalRequest._meta.fields]


@admin.register(ApprovalDecision)
class ApprovalDecisionAdmin(admin.ModelAdmin):
    list_display = (
        "approval_request",
        "decided_by",
        "decided_at",
        "decision",
    )
    readonly_fields = [field.name for field in ApprovalDecision._meta.fields]

    def has_add_permission(self, request: HttpRequest) -> bool:
        return False
