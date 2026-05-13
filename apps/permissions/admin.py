# house_management/apps/permissions/admin.py
from django.contrib import admin

from .models import Permission, Role, RoleAssignment, RolePermission


class RolePermissionInline(admin.TabularInline):
    model = RolePermission
    autocomplete_fields = ("permission",)
    extra = 0


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "code", "is_system")
    list_filter = ("is_system",)
    search_fields = ("name", "code", "description")
    inlines = (RolePermissionInline,)


@admin.register(Permission)
class PermissionAdmin(admin.ModelAdmin):
    list_display = ("id", "code", "name", "action", "resource")
    list_filter = ("action", "resource")
    search_fields = ("code", "name", "resource")


@admin.register(RolePermission)
class RolePermissionAdmin(admin.ModelAdmin):
    list_display = ("id", "role", "permission")
    search_fields = ("role__name", "permission__code")
    autocomplete_fields = ("role", "permission")


@admin.register(RoleAssignment)
class RoleAssignmentAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "role", "scope_type", "scope_id", "is_active", "starts_at", "ends_at")
    list_filter = ("scope_type", "is_active", "role")
    search_fields = ("user__email", "role__name", "scope_id")
    autocomplete_fields = ("user", "role", "assigned_by")
