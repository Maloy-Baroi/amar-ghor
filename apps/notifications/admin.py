# house_management/apps/notifications/admin.py
from django.contrib import admin

from .models import Notification, NotificationPreference


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ("id", "recipient", "notification_type", "channel", "status", "title", "scheduled_at", "sent_at", "read_at")
    list_filter = ("notification_type", "channel", "status", "scheduled_at")
    search_fields = ("recipient__email", "title", "message", "reference_type", "reference_id")
    autocomplete_fields = ("recipient",)


@admin.register(NotificationPreference)
class NotificationPreferenceAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "notification_type", "channel", "is_enabled")
    list_filter = ("notification_type", "channel", "is_enabled")
    search_fields = ("user__email",)
    autocomplete_fields = ("user",)
