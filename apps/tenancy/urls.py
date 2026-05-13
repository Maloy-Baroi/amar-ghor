# house_management/apps/tenancy/urls.py
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import AgreementTenantViewSet, RentalAgreementViewSet

router = DefaultRouter()
router.register(r"rental-agreements", RentalAgreementViewSet, basename="rental-agreement")
router.register(r"agreement-tenants", AgreementTenantViewSet, basename="agreement-tenant")

urlpatterns = [path("", include(router.urls))]
