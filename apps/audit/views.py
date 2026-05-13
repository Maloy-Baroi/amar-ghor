# house_management/apps/audit/views.py
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ReadOnlyModelViewSet

from .models import AuditLog
from .serializers import AuditLogSerializer


class AuditLogViewSet(ReadOnlyModelViewSet):
    queryset = AuditLog.objects.select_related("actor")
    serializer_class = AuditLogSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("action", "entity_type", "actor__email")
    ordering_fields = ("occurred_at",)
    filterset_fields = ("action", "entity_type", "actor")
