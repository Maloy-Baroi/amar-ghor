# house_management/apps/notifications/models.py
from django.db import models
from django.db.models import Q
from django.utils import timezone

from apps.accounts.models import SoftDeleteModel
from .choices import NotificationChannel, NotificationStatus, NotificationType


class Notification(SoftDeleteModel):
    recipient = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="notifications")
    notification_type = models.CharField(max_length=30, choices=NotificationType.choices, db_index=True)
    channel = models.CharField(max_length=20, choices=NotificationChannel.choices, default=NotificationChannel.IN_APP, db_index=True)
    status = models.CharField(max_length=20, choices=NotificationStatus.choices, default=NotificationStatus.PENDING, db_index=True)
    title = models.CharField(max_length=180)
    message = models.TextField()
    reference_type = models.CharField(max_length=40, blank=True, db_index=True)
    reference_id = models.PositiveBigIntegerField(null=True, blank=True, db_index=True)
    payload = models.JSONField(default=dict, blank=True)
    scheduled_at = models.DateTimeField(null=True, blank=True)
    sent_at = models.DateTimeField(null=True, blank=True)
    read_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        indexes = [models.Index(fields=["recipient", "status"]), models.Index(fields=["notification_type", "channel"]), models.Index(fields=["reference_type", "reference_id"])]

    def mark_sent(self):
        self.status = NotificationStatus.SENT
        self.sent_at = timezone.now()
        self.save(update_fields=["status", "sent_at", "updated_at"])

    def mark_read(self):
        self.status = NotificationStatus.READ
        self.read_at = timezone.now()
        self.save(update_fields=["status", "read_at", "updated_at"])

    def __str__(self):
        return f"{self.title} -> {self.recipient}"


class NotificationPreference(SoftDeleteModel):
    user = models.ForeignKey("accounts.User", on_delete=models.CASCADE, related_name="notification_preferences")
    notification_type = models.CharField(max_length=30, choices=NotificationType.choices)
    channel = models.CharField(max_length=20, choices=NotificationChannel.choices)
    is_enabled = models.BooleanField(default=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["user", "notification_type", "channel"], condition=Q(deleted_at__isnull=True), name="unique_notification_preference")]

    def __str__(self):
        return f"{self.user} {self.notification_type} via {self.channel}"
