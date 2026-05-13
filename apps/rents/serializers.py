# house_management/apps/rents/serializers.py
from rest_framework import serializers

from .models import RentCycle, RentSplit


class RentCycleSerializer(serializers.ModelSerializer):
    class Meta:
        model = RentCycle
        fields = "__all__"


class RentSplitSerializer(serializers.ModelSerializer):
    class Meta:
        model = RentSplit
        fields = "__all__"
