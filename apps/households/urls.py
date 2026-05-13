# house_management/apps/households/urls.py
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import HouseholdManagerViewSet, HouseholdMemberViewSet, HouseholdViewSet

router = DefaultRouter()
router.register(r"households", HouseholdViewSet, basename="household")
router.register(r"household-members", HouseholdMemberViewSet, basename="household-member")
router.register(r"household-managers", HouseholdManagerViewSet, basename="household-manager")

urlpatterns = [path("", include(router.urls))]
