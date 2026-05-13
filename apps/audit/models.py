# house_management/apps/audit/models.py
from django.db import models
from django.utils import timezone

from apps.accounts.models import TimeStampedModel


class AuditLog(TimeStampedModel):
    actor = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="audit_logs", null=True, blank=True)
    action = models.CharField(max_length=80, db_index=True)
    entity_type = models.CharField(max_length=80, db_index=True)
    entity_id = models.PositiveBigIntegerField(db_index=True)
    before = models.JSONField(default=dict, blank=True)
    after = models.JSONField(default=dict, blank=True)
    metadata = models.JSONField(default=dict, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    occurred_at = models.DateTimeField(default=timezone.now, db_index=True)

    class Meta:
        indexes = [models.Index(fields=["entity_type", "entity_id"]), models.Index(fields=["actor", "occurred_at"]), models.Index(fields=["action", "occurred_at"])]

    def save(self, *args, **kwargs):
        if self.pk:
            raise ValueError("AuditLog records are append-only and cannot be updated.")
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        raise ValueError("AuditLog records are append-only and cannot be deleted.")

    def __str__(self):
        return f"{self.action} {self.entity_type}:{self.entity_id}"
