# house_management/apps/bills/admin.py
from django.contrib import admin

from .models import Bill, BillSplit


@admin.register(Bill)
class BillAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "household", "bill_type", "billing_month", "billing_year", "amount", "status", "due_date", "paid_by_user")
    list_filter = ("bill_type", "status", "billing_year", "billing_month")
    search_fields = ("title", "household__name", "paid_by_user__email")
    autocomplete_fields = ("household", "paid_by_user")


@admin.register(BillSplit)
class BillSplitAdmin(admin.ModelAdmin):
    list_display = ("id", "bill", "member", "amount", "is_paid", "paid_at")
    list_filter = ("is_paid",)
    search_fields = ("bill__title", "member__user__email")
    autocomplete_fields = ("bill", "member")
