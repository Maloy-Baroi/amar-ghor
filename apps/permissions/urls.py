# house_management/apps/permissions/urls.py
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import PermissionViewSet, RoleAssignmentViewSet, RolePermissionViewSet, RoleViewSet

router = DefaultRouter()
router.register(r"roles", RoleViewSet, basename="role")
router.register(r"permissions", PermissionViewSet, basename="permission")
router.register(r"role-permissions", RolePermissionViewSet, basename="role-permission")
router.register(r"role-assignments", RoleAssignmentViewSet, basename="role-assignment")

urlpatterns = [path("", include(router.urls))]
