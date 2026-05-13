# house_management/apps/bills/serializers.py
from rest_framework import serializers

from .models import Bill, BillSplit


class BillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bill
        fields = "__all__"


class BillSplitSerializer(serializers.ModelSerializer):
    class Meta:
        model = BillSplit
        fields = "__all__"
