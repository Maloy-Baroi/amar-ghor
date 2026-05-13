# house_management/apps/permissions/models.py
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q

from apps.accounts.models import SoftDeleteModel, TimeStampedModel
from .choices import PermissionAction, ScopeType


class Role(TimeStampedModel):
    name = models.CharField(max_length=100, unique=True)
    code = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    is_system = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class Permission(TimeStampedModel):
    code = models.SlugField(max_length=120, unique=True)
    name = models.CharField(max_length=120)
    action = models.CharField(max_length=20, choices=PermissionAction.choices, db_index=True)
    resource = models.CharField(max_length=80)
    description = models.TextField(blank=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["action", "resource"], name="unique_permission_action_resource")]
        indexes = [models.Index(fields=["resource", "action"])]

    def __str__(self):
        return self.code


class RolePermission(TimeStampedModel):
    role = models.ForeignKey("permissions.Role", on_delete=models.CASCADE, related_name="role_permissions")
    permission = models.ForeignKey("permissions.Permission", on_delete=models.CASCADE, related_name="role_permissions")

    class Meta:
        constraints = [models.UniqueConstraint(fields=["role", "permission"], name="unique_role_permission")]

    def __str__(self):
        return f"{self.role} -> {self.permission}"


class RoleAssignment(SoftDeleteModel):
    user = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="role_assignments")
    role = models.ForeignKey("permissions.Role", on_delete=models.PROTECT, related_name="assignments")
    scope_type = models.CharField(max_length=30, choices=ScopeType.choices, db_index=True)
    scope_id = models.PositiveBigIntegerField(null=True, blank=True, db_index=True)
    assigned_by = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="granted_role_assignments", null=True, blank=True)
    is_active = models.BooleanField(default=True, db_index=True)
    starts_at = models.DateTimeField(null=True, blank=True)
    ends_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "role", "scope_type", "scope_id"], condition=Q(is_active=True, deleted_at__isnull=True), name="unique_active_role_assignment_scope"),
        ]
        indexes = [models.Index(fields=["user", "scope_type", "scope_id", "is_active"])]

    def clean(self):
        if self.scope_type == ScopeType.GLOBAL and self.scope_id is not None:
            raise ValidationError("Global role assignments must not have a scope_id.")
        if self.scope_type != ScopeType.GLOBAL and self.scope_id is None:
            raise ValidationError("Scoped role assignments require scope_id.")
        if self.ends_at and self.starts_at and self.ends_at <= self.starts_at:
            raise ValidationError("ends_at must be after starts_at.")

    def __str__(self):
        return f"{self.user} as {self.role} on {self.scope_type}:{self.scope_id or 'global'}"
