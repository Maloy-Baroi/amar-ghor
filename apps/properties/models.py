# house_management/apps/properties/models.py
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q

from apps.accounts.models import SoftDeleteModel
from .choices import FlatStatus, PropertyStatus, RoomType
from .validators import validate_non_negative_decimal, validate_positive_decimal


class Plot(SoftDeleteModel):
    name = models.CharField(max_length=150)
    code = models.CharField(max_length=50, unique=True)
    address = models.ForeignKey("accounts.Address", on_delete=models.PROTECT, related_name="plots")
    area_size = models.DecimalField(max_digits=12, decimal_places=2, validators=[validate_positive_decimal])
    status = models.CharField(max_length=32, choices=PropertyStatus.choices, default=PropertyStatus.ACTIVE, db_index=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} ({self.code})"


class Building(SoftDeleteModel):
    plot = models.ForeignKey("properties.Plot", on_delete=models.PROTECT, related_name="buildings")
    name = models.CharField(max_length=150)
    code = models.CharField(max_length=50)
    total_floors = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=32, choices=PropertyStatus.choices, default=PropertyStatus.ACTIVE, db_index=True)
    construction_year = models.PositiveIntegerField(null=True, blank=True)
    description = models.TextField(blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["plot", "code"], condition=Q(deleted_at__isnull=True), name="unique_active_building_code_per_plot"),
        ]
        indexes = [models.Index(fields=["plot", "code"])]

    def clean(self):
        if self.total_floors < 1:
            raise ValidationError("A building must have at least one floor.")

    def __str__(self):
        return f"{self.plot.code}-{self.code}"


class Floor(SoftDeleteModel):
    building = models.ForeignKey("properties.Building", on_delete=models.PROTECT, related_name="floors")
    floor_number = models.IntegerField()
    label = models.CharField(max_length=80, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["building", "floor_number"], condition=Q(deleted_at__isnull=True), name="unique_active_floor_per_building"),
        ]
        indexes = [models.Index(fields=["building", "floor_number"])]

    def __str__(self):
        return self.label or f"Floor {self.floor_number} - {self.building}"


class Flat(SoftDeleteModel):
    floor = models.ForeignKey("properties.Floor", on_delete=models.PROTECT, related_name="flats")
    flat_number = models.CharField(max_length=50)
    label = models.CharField(max_length=100, blank=True)
    size_sqft = models.DecimalField(max_digits=10, decimal_places=2, validators=[validate_positive_decimal])
    bedroom_count = models.PositiveIntegerField(default=0)
    bathroom_count = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=32, choices=FlatStatus.choices, default=FlatStatus.VACANT, db_index=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["floor", "flat_number"], condition=Q(deleted_at__isnull=True), name="unique_active_flat_number_per_floor"),
        ]
        indexes = [models.Index(fields=["floor", "flat_number"]), models.Index(fields=["status"])]

    def __str__(self):
        return self.label or f"Flat {self.flat_number}, {self.floor}"


class Room(SoftDeleteModel):
    flat = models.ForeignKey("properties.Flat", on_delete=models.PROTECT, related_name="rooms")
    room_number = models.CharField(max_length=50)
    room_type = models.CharField(max_length=32, choices=RoomType.choices, default=RoomType.BEDROOM, db_index=True)
    size_sqft = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, validators=[validate_positive_decimal])
    capacity = models.PositiveIntegerField(default=1)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["flat", "room_number"], condition=Q(deleted_at__isnull=True), name="unique_active_room_number_per_flat"),
        ]
        indexes = [models.Index(fields=["flat", "room_type"])]

    def clean(self):
        if self.capacity < 1:
            raise ValidationError("Room capacity must be at least one.")

    def __str__(self):
        return f"{self.room_type}: {self.room_number} - {self.flat}"


class PropertyMovement(SoftDeleteModel):
    user = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="property_movements")
    from_flat = models.ForeignKey("properties.Flat", on_delete=models.PROTECT, related_name="move_out_records", null=True, blank=True)
    to_flat = models.ForeignKey("properties.Flat", on_delete=models.PROTECT, related_name="move_in_records", null=True, blank=True)
    moved_at = models.DateTimeField(db_index=True)
    note = models.TextField(blank=True)

    def clean(self):
        if not self.from_flat and not self.to_flat:
            raise ValidationError("Either from_flat or to_flat is required.")
        if self.from_flat_id and self.to_flat_id and self.from_flat_id == self.to_flat_id:
            raise ValidationError("from_flat and to_flat cannot be the same.")

    def __str__(self):
        return f"Movement of {self.user} at {self.moved_at}"
