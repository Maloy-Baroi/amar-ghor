# house_management/apps/bills/views.py
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Bill, BillSplit
from .serializers import BillSerializer, BillSplitSerializer


class BillViewSet(viewsets.ModelViewSet):
    queryset = Bill.objects.select_related("household", "paid_by_user")
    serializer_class = BillSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("title", "household__name", "paid_by_user__email")
    ordering_fields = ("billing_year", "billing_month", "due_date")
    filterset_fields = ("status", "bill_type", "household")


class BillSplitViewSet(viewsets.ModelViewSet):
    queryset = BillSplit.objects.select_related("bill", "member")
    serializer_class = BillSplitSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("member__user__email",)
    ordering_fields = ("amount", "paid_at")
    filterset_fields = ("bill", "member", "is_paid")
