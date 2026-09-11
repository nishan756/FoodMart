from django.contrib import admin
from django.contrib.auth import get_user_model
from .models import PasswordResetToken

User = get_user_model()

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ["first_name" , "last_name" , "username" , "user_type" , "created_at"]
    list_per_page = 100
    list_filter = ["user_type"]

@admin.register(PasswordResetToken)
class PasswordResetTokenAdmin(admin.ModelAdmin):
    list_display = ["user" , "token" , "created_at" , "expires_at" , "is_active"]