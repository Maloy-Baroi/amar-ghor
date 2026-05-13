# house_management/apps/ownership/urls.py
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import OwnershipTransferViewSet, OwnershipViewSet

router = DefaultRouter()
router.register(r"ownerships", OwnershipViewSet, basename="ownership")
router.register(r"ownership-transfers", OwnershipTransferViewSet, basename="ownership-transfer")

urlpatterns = [path("", include(router.urls))]
