# house_management/apps/services/serializers.py
from rest_framework import serializers

from .models import ServiceProvider, ServiceRequest


class ServiceProviderSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceProvider
        fields = "__all__"


class ServiceRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceRequest
        fields = "__all__"
