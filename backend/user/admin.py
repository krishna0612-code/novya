
# user/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

class CustomUserAdmin(UserAdmin):
    model = User

    # Fields to display in admin list view
    list_display = ('id', 'username', 'first_name', 'last_name', 'email', 'phone', 'role', 'parent_email', 'is_staff', 'is_active')
    
    # Fields that can be filtered in admin
    list_filter = ('role', 'is_staff', 'is_active')

    # Fields for searching users
    search_fields = ('username', 'email', 'phone', 'parent_email')
    
    # Fields to display when viewing a single user
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal Info', {'fields': ('first_name', 'last_name', 'email', 'phone', 'role', 'parent_email')}),
        ('Permissions', {'fields': ('is_staff', 'is_active', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'password1', 'password2', 'email', 'first_name', 'last_name', 'phone', 'role', 'parent_email', 'is_staff', 'is_active')}
        ),
    )

admin.site.register(User, CustomUserAdmin)


