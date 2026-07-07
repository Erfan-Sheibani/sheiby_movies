# admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'email', 'mobile', 'user_type', 'is_staff']
    list_filter = ['user_type', 'is_staff', 'is_active']

    #FAGHAT BARA NAMAYESHhhhhh
    readonly_fields = ['date_joined', 'last_login']

    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('اطلاعات شخصی', {'fields': ('email', 'mobile', 'shomare_kart')}),
        ('دسترسی‌ها', {'fields': ('user_type', 'is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('تاریخ‌ها', {'fields': ('date_joined', 'last_login')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'password1', 'password2', 'user_type', 'email', 'mobile'),
        }),
    )

    search_fields = ['username', 'email', 'mobile']
    ordering = ['username']