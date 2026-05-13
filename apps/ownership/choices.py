# house_management/apps/ownership/choices.py
from django.db import models


class OwnershipScopeType(models.TextChoices):
    PLOT = "plot", "Plot"
    BUILDING = "building", "Building"
    FLOOR = "floor", "Floor"
    FLAT = "flat", "Flat"


class OwnershipStatus(models.TextChoices):
    ACTIVE = "active", "Active"
    TRANSFERRED = "transferred", "Transferred"
    DISPUTED = "disputed", "Disputed"
    CANCELLED = "cancelled", "Cancelled"
