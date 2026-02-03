from django.contrib import admin

from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ["id", "patient", "scheduled_at", "status", "created_at"]
    readonly_fields = ["id", "created_at"]

    def has_delete_permission(self, request, obj=None) -> bool:
        return False
