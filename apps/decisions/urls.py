# house_management/apps/decisions/urls.py
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import ManagerDecisionViewSet, ManagerVoteViewSet

router = DefaultRouter()
router.register(r"manager-decisions", ManagerDecisionViewSet, basename="manager-decision")
router.register(r"manager-votes", ManagerVoteViewSet, basename="manager-vote")

urlpatterns = [path("", include(router.urls))]
