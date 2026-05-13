# house_management/apps/accounts/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from .models import Address, User, UserProfile


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    list_display = ("id", "email", "first_name", "last_name", "phone", "user_type", "is_active", "is_staff")
    list_filter = ("user_type", "is_active", "is_staff", "is_email_verified", "is_phone_verified")
    search_fields = ("email", "first_name", "last_name", "phone")
    ordering = ("email",)
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        (None, {"fields": ("email", "username", "password")}),
        ("Personal info", {"fields": ("first_name", "last_name", "phone", "user_type")}),
        ("Verification", {"fields": ("is_email_verified", "is_phone_verified")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        ("Important dates", {"fields": ("last_login", "date_joined", "created_at", "updated_at", "deleted_at")}),
    )


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "gender", "occupation", "verification_status", "verified_at")
    list_filter = ("gender", "verification_status")
    search_fields = ("user__email", "user__first_name", "user__last_name", "nid_number", "passport_number")
    autocomplete_fields = ("user",)


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "address_type", "city", "district", "country", "is_primary")
    list_filter = ("address_type", "city", "district", "country", "is_primary")
    search_fields = ("user__email", "line_1", "line_2", "city", "district", "postal_code")
    autocomplete_fields = ("user",)
