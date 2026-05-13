# house_management/apps/properties/urls.py
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    BuildingViewSet,
    FlatViewSet,
    FloorViewSet,
    PlotViewSet,
    PropertyMovementViewSet,
    RoomViewSet,
)

router = DefaultRouter()
router.register(r"plots", PlotViewSet, basename="plot")
router.register(r"buildings", BuildingViewSet, basename="building")
router.register(r"floors", FloorViewSet, basename="floor")
router.register(r"flats", FlatViewSet, basename="flat")
router.register(r"rooms", RoomViewSet, basename="room")
router.register(r"property-movements", PropertyMovementViewSet, basename="property-movement")

urlpatterns = [path("", include(router.urls))]
