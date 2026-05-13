# house_management/apps/services/admin.py
from django.contrib import admin

from .models import ServiceProvider, ServiceRequest


@admin.register(ServiceProvider)
class ServiceProviderAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "service_type", "company_name", "rating", "is_active")
    list_filter = ("service_type", "is_active")
    search_fields = ("user__email", "company_name")
    autocomplete_fields = ("user",)


@admin.register(ServiceRequest)
class ServiceRequestAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "household", "requested_by", "provider", "service_type", "priority", "status", "scheduled_at", "completed_at")
    list_filter = ("service_type", "priority", "status")
    search_fields = ("title", "household__name", "requested_by__email", "provider__company_name")
    autocomplete_fields = ("household", "requested_by", "provider")
