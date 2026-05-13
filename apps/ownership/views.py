# house_management/apps/ownership/views.py
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Ownership, OwnershipTransfer
from .serializers import OwnershipSerializer, OwnershipTransferSerializer


class OwnershipViewSet(viewsets.ModelViewSet):
    queryset = Ownership.objects.select_related("owner")
    serializer_class = OwnershipSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("owner__email", "document_number", "scope_id")
    ordering_fields = ("started_at", "share_percentage")
    filterset_fields = ("scope_type", "status", "owner")


class OwnershipTransferViewSet(viewsets.ModelViewSet):
    queryset = OwnershipTransfer.objects.select_related("from_owner", "to_owner", "ownership")
    serializer_class = OwnershipTransferSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("document_number", "from_owner__email", "to_owner__email")
    ordering_fields = ("transferred_at", "share_percentage")
    filterset_fields = ("ownership",)
