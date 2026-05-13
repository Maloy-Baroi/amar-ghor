# house_management/apps/ownership/admin.py
from django.contrib import admin

from .models import Ownership, OwnershipTransfer


@admin.register(Ownership)
class OwnershipAdmin(admin.ModelAdmin):
    list_display = ("id", "owner", "scope_type", "scope_id", "share_percentage", "status", "started_at", "ended_at")
    list_filter = ("scope_type", "status", "started_at")
    search_fields = ("owner__email", "owner__first_name", "owner__last_name", "document_number", "scope_id")
    autocomplete_fields = ("owner",)


@admin.register(OwnershipTransfer)
class OwnershipTransferAdmin(admin.ModelAdmin):
    list_display = ("id", "ownership", "from_owner", "to_owner", "share_percentage", "transferred_at")
    list_filter = ("transferred_at",)
    search_fields = ("from_owner__email", "to_owner__email", "document_number")
    autocomplete_fields = ("ownership", "from_owner", "to_owner")
