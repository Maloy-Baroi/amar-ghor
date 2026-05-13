# house_management/apps/tenancy/serializers.py
from rest_framework import serializers

from .models import AgreementTenant, RentalAgreement


class RentalAgreementSerializer(serializers.ModelSerializer):
    class Meta:
        model = RentalAgreement
        fields = "__all__"


class AgreementTenantSerializer(serializers.ModelSerializer):
    class Meta:
        model = AgreementTenant
        fields = "__all__"
