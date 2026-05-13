# house_management/apps/payments/serializers.py
from rest_framework import serializers

from .models import Due, Payment, PaymentAllocation


class DueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Due
        fields = "__all__"


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = "__all__"


class PaymentAllocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentAllocation
        fields = "__all__"
