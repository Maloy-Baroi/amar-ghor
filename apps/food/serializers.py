# house_management/apps/food/serializers.py
from rest_framework import serializers

from .models import FoodPurchase, MealCost, MealOptIn, MealSchedule, Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"


class FoodPurchaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoodPurchase
        fields = "__all__"


class MealScheduleSerializer(serializers.ModelSerializer):
    class Meta:
        model = MealSchedule
        fields = "__all__"


class MealOptInSerializer(serializers.ModelSerializer):
    class Meta:
        model = MealOptIn
        fields = "__all__"


class MealCostSerializer(serializers.ModelSerializer):
    class Meta:
        model = MealCost
        fields = "__all__"
