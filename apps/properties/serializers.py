# house_management/apps/properties/serializers.py
from rest_framework import serializers

from .models import Building, Flat, Floor, Plot, PropertyMovement, Room


class PlotSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plot
        fields = "__all__"


class BuildingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Building
        fields = "__all__"


class FloorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Floor
        fields = "__all__"


class FlatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Flat
        fields = "__all__"


class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = "__all__"


class PropertyMovementSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyMovement
        fields = "__all__"
