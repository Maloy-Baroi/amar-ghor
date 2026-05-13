# house_management/apps/services/choices.py
from django.db import models


class ServiceType(models.TextChoices):
    CLEANING = "cleaning", "Cleaning"
    REPAIR = "repair", "Repair"
    SECURITY = "security", "Security"
    INTERNET = "internet", "Internet"
    DELIVERY = "delivery", "Delivery"
    OTHER = "other", "Other"


class ServiceRequestStatus(models.TextChoices):
    OPEN = "open", "Open"
    ASSIGNED = "assigned", "Assigned"
    IN_PROGRESS = "in_progress", "In Progress"
    COMPLETED = "completed", "Completed"
    CANCELLED = "cancelled", "Cancelled"


class ServicePriority(models.TextChoices):
    LOW = "low", "Low"
    MEDIUM = "medium", "Medium"
    HIGH = "high", "High"
    URGENT = "urgent", "Urgent"
