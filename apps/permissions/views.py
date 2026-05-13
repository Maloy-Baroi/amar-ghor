# house_management/apps/permissions/views.py
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Permission, Role, RoleAssignment, RolePermission
from .serializers import PermissionSerializer, RoleAssignmentSerializer, RolePermissionSerializer, RoleSerializer


class RoleViewSet(viewsets.ModelViewSet):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("name", "code")
    ordering_fields = ("name",)
    filterset_fields = ("is_system",)


class PermissionViewSet(viewsets.ModelViewSet):
    queryset = Permission.objects.all()
    serializer_class = PermissionSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("code", "name", "resource")
    ordering_fields = ("resource", "action")
    filterset_fields = ("action", "resource")


class RolePermissionViewSet(viewsets.ModelViewSet):
    queryset = RolePermission.objects.select_related("role", "permission")
    serializer_class = RolePermissionSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("role__name", "permission__code")
    ordering_fields = ("id",)
    filterset_fields = ("role", "permission")


class RoleAssignmentViewSet(viewsets.ModelViewSet):
    queryset = RoleAssignment.objects.select_related("role", "user", "assigned_by")
    serializer_class = RoleAssignmentSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("user__email", "role__name")
    ordering_fields = ("starts_at", "ends_at")
    filterset_fields = ("scope_type", "is_active", "role", "user")
