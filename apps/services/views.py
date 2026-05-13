# house_management/apps/services/views.py
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import ServiceProvider, ServiceRequest
from .serializers import ServiceProviderSerializer, ServiceRequestSerializer


class ServiceProviderViewSet(viewsets.ModelViewSet):
    queryset = ServiceProvider.objects.select_related("user")
    serializer_class = ServiceProviderSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("user__email", "company_name")
    ordering_fields = ("rating",)
    filterset_fields = ("service_type", "is_active")


class ServiceRequestViewSet(viewsets.ModelViewSet):
    queryset = ServiceRequest.objects.select_related("household", "requested_by", "provider")
    serializer_class = ServiceRequestSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("title", "household__name", "requested_by__email")
    ordering_fields = ("scheduled_at", "completed_at")
    filterset_fields = ("status", "service_type", "priority", "household")
