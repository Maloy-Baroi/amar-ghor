# house_management/apps/payments/views.py
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Due, Payment, PaymentAllocation
from .serializers import DueSerializer, PaymentAllocationSerializer, PaymentSerializer


class DueViewSet(viewsets.ModelViewSet):
    queryset = Due.objects.select_related("user", "household")
    serializer_class = DueSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("user__email", "reference_id")
    ordering_fields = ("due_date", "amount")
    filterset_fields = ("status", "reference_type", "user", "household")

    def get_queryset(self):
        qs = super().get_queryset()
        if self.request.user.is_staff:
            return qs
        return qs.filter(user=self.request.user)


class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.select_related("payer", "receiver", "household")
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("payer__email", "receiver__email", "transaction_id")
    ordering_fields = ("paid_at", "amount")
    filterset_fields = ("status", "method", "reference_type", "payer", "receiver")

    def get_queryset(self):
        qs = super().get_queryset()
        if self.request.user.is_staff:
            return qs
        return qs.filter(payer=self.request.user)


class PaymentAllocationViewSet(viewsets.ModelViewSet):
    queryset = PaymentAllocation.objects.select_related("payment", "due")
    serializer_class = PaymentAllocationSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("payment__transaction_id", "due__user__email")
    ordering_fields = ("amount",)
    filterset_fields = ("payment", "due")
