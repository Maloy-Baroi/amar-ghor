# house_management/apps/notifications/choices.py
from django.db import models


class NotificationType(models.TextChoices):
    RENT = "rent", "Rent"
    BILL = "bill", "Bill"
    FOOD = "food", "Food"
    PAYMENT = "payment", "Payment"
    DECISION = "decision", "Decision"
    SERVICE = "service", "Service"
    SYSTEM = "system", "System"


class NotificationChannel(models.TextChoices):
    IN_APP = "in_app", "In App"
    EMAIL = "email", "Email"
    SMS = "sms", "SMS"
    PUSH = "push", "Push"


class NotificationStatus(models.TextChoices):
    PENDING = "pending", "Pending"
    SENT = "sent", "Sent"
    READ = "read", "Read"
    FAILED = "failed", "Failed"
