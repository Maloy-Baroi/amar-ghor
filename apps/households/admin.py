# house_management/apps/households/admin.py
from django.contrib import admin

from .models import Household, HouseholdManager, HouseholdMember


@admin.register(Household)
class HouseholdAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "flat", "rental_agreement", "status", "meal_cutoff_hour", "menu_change_cutoff_hour")
    list_filter = ("status",)
    search_fields = ("name", "flat__flat_number", "rental_agreement__agreement_number")
    autocomplete_fields = ("flat", "rental_agreement")


@admin.register(HouseholdMember)
class HouseholdMemberAdmin(admin.ModelAdmin):
    list_display = ("id", "household", "user", "role", "status", "joined_at", "left_at")
    list_filter = ("role", "status")
    search_fields = ("household__name", "user__email", "user__first_name", "user__last_name")
    autocomplete_fields = ("household", "user")


@admin.register(HouseholdManager)
class HouseholdManagerAdmin(admin.ModelAdmin):
    list_display = ("id", "household", "member", "is_active", "started_at", "ended_at", "assigned_by")
    list_filter = ("is_active", "started_at")
    search_fields = ("household__name", "member__user__email")
    autocomplete_fields = ("household", "member", "assigned_by")
