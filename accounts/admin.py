from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("业务信息", {"fields": ("display_name", "phone", "department")}),
    )
    list_display = ("username", "display_name", "email", "department", "is_staff")
    search_fields = ("username", "display_name", "email", "phone")
