# house_management/apps/tenancy/choices.py
from django.db import models


class RentalAgreementStatus(models.TextChoices):
    DRAFT = "draft", "Draft"
    ACTIVE = "active", "Active"
    TERMINATED = "terminated", "Terminated"
    EXPIRED = "expired", "Expired"
    CANCELLED = "cancelled", "Cancelled"


class TenantStatus(models.TextChoices):
    ACTIVE = "active", "Active"
    MOVED_OUT = "moved_out", "Moved Out"
    REMOVED = "removed", "Removed"
