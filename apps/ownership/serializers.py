# house_management/apps/ownership/serializers.py
from rest_framework import serializers

from .models import Ownership, OwnershipTransfer


class OwnershipSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ownership
        fields = "__all__"


class OwnershipTransferSerializer(serializers.ModelSerializer):
    class Meta:
        model = OwnershipTransfer
        fields = "__all__"
