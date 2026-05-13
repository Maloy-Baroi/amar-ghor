# house_management/apps/permissions/choices.py
from django.db import models


class ScopeType(models.TextChoices):
    GLOBAL = "global", "Global"
    PLOT = "plot", "Plot"
    BUILDING = "building", "Building"
    FLOOR = "floor", "Floor"
    FLAT = "flat", "Flat"
    HOUSEHOLD = "household", "Household"


class PermissionAction(models.TextChoices):
    VIEW = "view", "View"
    CREATE = "create", "Create"
    UPDATE = "update", "Update"
    DELETE = "delete", "Delete"
    APPROVE = "approve", "Approve"
    MANAGE = "manage", "Manage"
