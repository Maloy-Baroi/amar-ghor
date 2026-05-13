# house_management/apps/notifications/views.py
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Notification, NotificationPreference
from .serializers import NotificationPreferenceSerializer, NotificationSerializer


class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.select_related("recipient")
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("title", "message", "recipient__email")
    ordering_fields = ("scheduled_at", "sent_at", "read_at")
    filterset_fields = ("status", "channel", "notification_type", "recipient")

    def get_queryset(self):
        qs = super().get_queryset()
        if self.request.user.is_staff:
            return qs
        return qs.filter(recipient=self.request.user)

    @action(detail=True, methods=["post"])
    def mark_read(self, request, pk=None):
        notification = self.get_object()
        notification.mark_read()
        return Response(self.get_serializer(notification).data)

    @action(detail=True, methods=["post"])
    def mark_sent(self, request, pk=None):
        notification = self.get_object()
        notification.mark_sent()
        return Response(self.get_serializer(notification).data)


class NotificationPreferenceViewSet(viewsets.ModelViewSet):
    queryset = NotificationPreference.objects.select_related("user")
    serializer_class = NotificationPreferenceSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("user__email",)
    ordering_fields = ("id",)
    filterset_fields = ("notification_type", "channel", "is_enabled")

    def get_queryset(self):
        qs = super().get_queryset()
        if self.request.user.is_staff:
            return qs
        return qs.filter(user=self.request.user)
