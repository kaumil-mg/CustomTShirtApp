from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'role', 'affiliate_code', 'is_staff')
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Roles & Affiliate', {'fields': ('role', 'affiliate_code')}),
    )
