# house_management/apps/properties/admin.py
from django.contrib import admin

from .models import Building, Flat, Floor, Plot, PropertyMovement, Room


@admin.register(Plot)
class PlotAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "code", "status", "area_size", "address")
    list_filter = ("status", "address__city", "address__district")
    search_fields = ("name", "code", "address__line_1", "address__city")
    autocomplete_fields = ("address",)


@admin.register(Building)
class BuildingAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "code", "plot", "total_floors", "status")
    list_filter = ("status", "plot")
    search_fields = ("name", "code", "plot__name", "plot__code")
    autocomplete_fields = ("plot",)


@admin.register(Floor)
class FloorAdmin(admin.ModelAdmin):
    list_display = ("id", "building", "floor_number", "label")
    list_filter = ("building",)
    search_fields = ("label", "building__name", "building__code")
    autocomplete_fields = ("building",)


@admin.register(Flat)
class FlatAdmin(admin.ModelAdmin):
    list_display = ("id", "flat_number", "label", "floor", "size_sqft", "status")
    list_filter = ("status", "floor__building")
    search_fields = ("flat_number", "label", "floor__building__name")
    autocomplete_fields = ("floor",)


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ("id", "room_number", "room_type", "flat", "capacity", "size_sqft")
    list_filter = ("room_type", "flat__floor__building")
    search_fields = ("room_number", "flat__flat_number", "flat__label")
    autocomplete_fields = ("flat",)


@admin.register(PropertyMovement)
class PropertyMovementAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "from_flat", "to_flat", "moved_at")
    list_filter = ("moved_at",)
    search_fields = ("user__email", "user__first_name", "user__last_name", "note")
    autocomplete_fields = ("user", "from_flat", "to_flat")
