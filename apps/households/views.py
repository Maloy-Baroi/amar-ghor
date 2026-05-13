# house_management/apps/households/views.py
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Household, HouseholdManager, HouseholdMember
from .serializers import HouseholdManagerSerializer, HouseholdMemberSerializer, HouseholdSerializer


class HouseholdViewSet(viewsets.ModelViewSet):
    queryset = Household.objects.select_related("flat", "rental_agreement")
    serializer_class = HouseholdSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("name", "flat__flat_number", "rental_agreement__agreement_number")
    ordering_fields = ("name",)
    filterset_fields = ("status", "flat")


class HouseholdMemberViewSet(viewsets.ModelViewSet):
    queryset = HouseholdMember.objects.select_related("household", "user")
    serializer_class = HouseholdMemberSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("household__name", "user__email")
    ordering_fields = ("joined_at",)
    filterset_fields = ("role", "status", "household", "user")


class HouseholdManagerViewSet(viewsets.ModelViewSet):
    queryset = HouseholdManager.objects.select_related("household", "member", "assigned_by")
    serializer_class = HouseholdManagerSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("household__name", "member__user__email")
    ordering_fields = ("started_at",)
    filterset_fields = ("is_active", "household")
