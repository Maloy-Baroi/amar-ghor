# house_management/apps/food/admin.py
from django.contrib import admin

from .models import FoodPurchase, MealCost, MealOptIn, MealSchedule, Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "unit", "default_unit_price", "is_active")
    list_filter = ("unit", "is_active")
    search_fields = ("name",)


@admin.register(FoodPurchase)
class FoodPurchaseAdmin(admin.ModelAdmin):
    list_display = ("id", "household", "product", "purchased_by", "quantity", "unit_price", "purchased_at")
    list_filter = ("purchased_at", "product__unit")
    search_fields = ("household__name", "product__name", "purchased_by__email")
    autocomplete_fields = ("household", "product", "purchased_by")


@admin.register(MealSchedule)
class MealScheduleAdmin(admin.ModelAdmin):
    list_display = ("id", "household", "meal_date", "meal_type", "menu_updated_by", "menu_updated_at")
    list_filter = ("meal_type", "meal_date")
    search_fields = ("household__name", "menu")
    autocomplete_fields = ("household", "menu_updated_by")


@admin.register(MealOptIn)
class MealOptInAdmin(admin.ModelAdmin):
    list_display = ("id", "schedule", "member", "status", "quantity", "changed_at")
    list_filter = ("status", "schedule__meal_type", "schedule__meal_date")
    search_fields = ("member__user__email", "schedule__household__name")
    autocomplete_fields = ("schedule", "member")


@admin.register(MealCost)
class MealCostAdmin(admin.ModelAdmin):
    list_display = ("id", "schedule", "total_cost", "cost_per_unit")
    search_fields = ("schedule__household__name",)
    autocomplete_fields = ("schedule",)
