# house_management/apps/tenancy/admin.py
from django.contrib import admin

from .models import AgreementTenant, RentalAgreement


@admin.register(RentalAgreement)
class RentalAgreementAdmin(admin.ModelAdmin):
    list_display = ("id", "agreement_number", "flat", "primary_tenant", "status", "start_date", "end_date", "monthly_rent")
    list_filter = ("status", "start_date")
    search_fields = ("agreement_number", "flat__flat_number", "primary_tenant__email")
    autocomplete_fields = ("flat", "primary_tenant")


@admin.register(AgreementTenant)
class AgreementTenantAdmin(admin.ModelAdmin):
    list_display = ("id", "agreement", "user", "status", "joined_at", "left_at", "is_primary")
    list_filter = ("status", "is_primary")
    search_fields = ("agreement__agreement_number", "user__email")
    autocomplete_fields = ("agreement", "user")
