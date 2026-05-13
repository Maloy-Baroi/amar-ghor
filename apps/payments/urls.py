# house_management/apps/payments/urls.py
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import DueViewSet, PaymentAllocationViewSet, PaymentViewSet

router = DefaultRouter()
router.register(r"dues", DueViewSet, basename="due")
router.register(r"payments", PaymentViewSet, basename="payment")
router.register(r"payment-allocations", PaymentAllocationViewSet, basename="payment-allocation")

urlpatterns = [path("", include(router.urls))]
