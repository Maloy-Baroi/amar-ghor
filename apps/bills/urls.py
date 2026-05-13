# house_management/apps/bills/urls.py
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import BillSplitViewSet, BillViewSet

router = DefaultRouter()
router.register(r"bills", BillViewSet, basename="bill")
router.register(r"bill-splits", BillSplitViewSet, basename="bill-split")

urlpatterns = [path("", include(router.urls))]
