# house_management/apps/properties/choices.py
from django.db import models


class PropertyStatus(models.TextChoices):
    PLANNED = "planned", "Planned"
    UNDER_CONSTRUCTION = "under_construction", "Under Construction"
    ACTIVE = "active", "Active"
    INACTIVE = "inactive", "Inactive"
    ARCHIVED = "archived", "Archived"


class FlatStatus(models.TextChoices):
    VACANT = "vacant", "Vacant"
    OCCUPIED = "occupied", "Occupied"
    RESERVED = "reserved", "Reserved"
    MAINTENANCE = "maintenance", "Maintenance"


class RoomType(models.TextChoices):
    BEDROOM = "bedroom", "Bedroom"
    DRAWING = "drawing", "Drawing"
    DINING = "dining", "Dining"
    KITCHEN = "kitchen", "Kitchen"
    BATHROOM = "bathroom", "Bathroom"
    BALCONY = "balcony", "Balcony"
    STORE = "store", "Store"
    OTHER = "other", "Other"
