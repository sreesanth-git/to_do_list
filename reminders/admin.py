from django.contrib import admin

from .models import Reminder


@admin.register(Reminder)
class ReminderAdmin(admin.ModelAdmin):
    list_display = ("title", "user", "remind_at", "dismissed")
    list_filter = ("dismissed",)
    search_fields = ("title", "message", "user__username")
