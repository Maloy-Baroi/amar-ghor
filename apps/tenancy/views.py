# house_management/apps/tenancy/views.py
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import AgreementTenant, RentalAgreement
from .serializers import AgreementTenantSerializer, RentalAgreementSerializer


class RentalAgreementViewSet(viewsets.ModelViewSet):
    queryset = RentalAgreement.objects.select_related("flat", "primary_tenant")
    serializer_class = RentalAgreementSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("agreement_number", "flat__flat_number", "primary_tenant__email")
    ordering_fields = ("start_date", "monthly_rent")
    filterset_fields = ("status", "flat", "primary_tenant")


class AgreementTenantViewSet(viewsets.ModelViewSet):
    queryset = AgreementTenant.objects.select_related("agreement", "user")
    serializer_class = AgreementTenantSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("agreement__agreement_number", "user__email")
    ordering_fields = ("joined_at",)
    filterset_fields = ("status", "agreement", "user")
