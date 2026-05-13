# house_management/apps/food/views.py
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import FoodPurchase, MealCost, MealOptIn, MealSchedule, Product
from .serializers import (
    FoodPurchaseSerializer,
    MealCostSerializer,
    MealOptInSerializer,
    MealScheduleSerializer,
    ProductSerializer,
)


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("name",)
    ordering_fields = ("name",)
    filterset_fields = ("is_active", "unit")


class FoodPurchaseViewSet(viewsets.ModelViewSet):
    queryset = FoodPurchase.objects.select_related("household", "product", "purchased_by")
    serializer_class = FoodPurchaseSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("product__name", "purchased_by__email", "household__name")
    ordering_fields = ("purchased_at",)
    filterset_fields = ("household", "product")


class MealScheduleViewSet(viewsets.ModelViewSet):
    queryset = MealSchedule.objects.select_related("household", "menu_updated_by")
    serializer_class = MealScheduleSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("menu", "household__name")
    ordering_fields = ("meal_date",)
    filterset_fields = ("household", "meal_type", "meal_date")


class MealOptInViewSet(viewsets.ModelViewSet):
    queryset = MealOptIn.objects.select_related("schedule", "member")
    serializer_class = MealOptInSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("member__user__email",)
    ordering_fields = ("changed_at",)
    filterset_fields = ("schedule", "member", "status")


class MealCostViewSet(viewsets.ModelViewSet):
    queryset = MealCost.objects.select_related("schedule")
    serializer_class = MealCostSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("schedule__household__name",)
    ordering_fields = ("total_cost",)
    filterset_fields = ("schedule",)
