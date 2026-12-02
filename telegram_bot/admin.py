from django.contrib import admin

from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "telegram_chat_id")
    search_fields = ("user__username", "telegram_chat_id")
