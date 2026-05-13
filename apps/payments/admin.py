# house_management/apps/payments/admin.py
from django.contrib import admin

from .models import Due, Payment, PaymentAllocation


@admin.register(Due)
class DueAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "household", "reference_type", "reference_id", "amount", "paid_amount", "due_date", "status")
    list_filter = ("reference_type", "status", "due_date")
    search_fields = ("user__email", "household__name", "reference_id")
    autocomplete_fields = ("user", "household")


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ("id", "payer", "receiver", "household", "reference_type", "reference_id", "amount", "method", "status", "paid_at")
    list_filter = ("method", "status", "reference_type")
    search_fields = ("payer__email", "receiver__email", "transaction_id", "reference_id")
    autocomplete_fields = ("payer", "receiver", "household")


@admin.register(PaymentAllocation)
class PaymentAllocationAdmin(admin.ModelAdmin):
    list_display = ("id", "payment", "due", "amount")
    search_fields = ("payment__transaction_id", "due__user__email")
    autocomplete_fields = ("payment", "due")
