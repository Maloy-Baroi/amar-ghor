# house_management/apps/rents/admin.py
from django.contrib import admin

from .models import RentCycle, RentSplit


@admin.register(RentCycle)
class RentCycleAdmin(admin.ModelAdmin):
    list_display = ("id", "household", "rental_agreement", "month", "year", "base_rent", "service_charge", "discount", "due_date", "status")
    list_filter = ("status", "year", "month")
    search_fields = ("household__name", "rental_agreement__agreement_number")
    autocomplete_fields = ("household", "rental_agreement")


@admin.register(RentSplit)
class RentSplitAdmin(admin.ModelAdmin):
    list_display = ("id", "rent_cycle", "member", "percentage", "amount", "status", "paid_at")
    list_filter = ("status",)
    search_fields = ("rent_cycle__household__name", "member__user__email")
    autocomplete_fields = ("rent_cycle", "member")
