# house_management/apps/rents/views.py
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import RentCycle, RentSplit
from .serializers import RentCycleSerializer, RentSplitSerializer


class RentCycleViewSet(viewsets.ModelViewSet):
    queryset = RentCycle.objects.select_related("household", "rental_agreement")
    serializer_class = RentCycleSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("household__name", "rental_agreement__agreement_number")
    ordering_fields = ("year", "month", "due_date")
    filterset_fields = ("status", "household", "year", "month")


class RentSplitViewSet(viewsets.ModelViewSet):
    queryset = RentSplit.objects.select_related("rent_cycle", "member")
    serializer_class = RentSplitSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("member__user__email",)
    ordering_fields = ("amount", "paid_at")
    filterset_fields = ("status", "rent_cycle", "member")
