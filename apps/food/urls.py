# house_management/apps/food/urls.py
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import FoodPurchaseViewSet, MealCostViewSet, MealOptInViewSet, MealScheduleViewSet, ProductViewSet

router = DefaultRouter()
router.register(r"products", ProductViewSet, basename="product")
router.register(r"food-purchases", FoodPurchaseViewSet, basename="food-purchase")
router.register(r"meal-schedules", MealScheduleViewSet, basename="meal-schedule")
router.register(r"meal-opt-ins", MealOptInViewSet, basename="meal-opt-in")
router.register(r"meal-costs", MealCostViewSet, basename="meal-cost")

urlpatterns = [path("", include(router.urls))]
