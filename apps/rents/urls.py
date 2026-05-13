# house_management/apps/rents/urls.py
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import RentCycleViewSet, RentSplitViewSet

router = DefaultRouter()
router.register(r"rent-cycles", RentCycleViewSet, basename="rent-cycle")
router.register(r"rent-splits", RentSplitViewSet, basename="rent-split")

urlpatterns = [path("", include(router.urls))]
