# house_management/apps/properties/views.py
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Building, Flat, Floor, Plot, PropertyMovement, Room
from .serializers import (
    BuildingSerializer,
    FlatSerializer,
    FloorSerializer,
    PlotSerializer,
    PropertyMovementSerializer,
    RoomSerializer,
)


class PlotViewSet(viewsets.ModelViewSet):
    queryset = Plot.objects.select_related("address")
    serializer_class = PlotSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("name", "code", "address__line_1")
    ordering_fields = ("name", "code", "area_size")
    filterset_fields = ("status",)


class BuildingViewSet(viewsets.ModelViewSet):
    queryset = Building.objects.select_related("plot")
    serializer_class = BuildingSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("name", "code", "plot__code")
    ordering_fields = ("name", "code", "total_floors")
    filterset_fields = ("status", "plot")


class FloorViewSet(viewsets.ModelViewSet):
    queryset = Floor.objects.select_related("building")
    serializer_class = FloorSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("label", "building__code")
    ordering_fields = ("floor_number",)
    filterset_fields = ("building",)


class FlatViewSet(viewsets.ModelViewSet):
    queryset = Flat.objects.select_related("floor", "floor__building")
    serializer_class = FlatSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("flat_number", "label", "floor__building__code")
    ordering_fields = ("flat_number", "size_sqft")
    filterset_fields = ("status", "floor")


class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.select_related("flat", "flat__floor", "flat__floor__building")
    serializer_class = RoomSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("room_number", "flat__flat_number")
    ordering_fields = ("room_number", "capacity", "size_sqft")
    filterset_fields = ("room_type", "flat")


class PropertyMovementViewSet(viewsets.ModelViewSet):
    queryset = PropertyMovement.objects.select_related("user", "from_flat", "to_flat")
    serializer_class = PropertyMovementSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("user__email", "note")
    ordering_fields = ("moved_at",)
    filterset_fields = ("user", "from_flat", "to_flat")
