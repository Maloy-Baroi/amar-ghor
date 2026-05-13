# house_management/apps/decisions/admin.py
from django.contrib import admin

from .models import ManagerDecision, ManagerVote


@admin.register(ManagerDecision)
class ManagerDecisionAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "household", "decision_type", "status", "majority_required", "created_by", "opened_at", "closed_at")
    list_filter = ("decision_type", "status", "opened_at")
    search_fields = ("title", "household__name", "created_by__email")
    autocomplete_fields = ("household", "created_by", "owner_override_by")


@admin.register(ManagerVote)
class ManagerVoteAdmin(admin.ModelAdmin):
    list_display = ("id", "decision", "manager", "choice", "voted_at")
    list_filter = ("choice", "voted_at")
    search_fields = ("decision__title", "manager__member__user__email")
    autocomplete_fields = ("decision", "manager")
