from django.contrib import admin

from .models import CalendarEvent


@admin.register(CalendarEvent)
class CalendarEventAdmin(admin.ModelAdmin):
    list_display = ("title", "user", "date", "start_time")
    list_filter = ("date",)
    search_fields = ("title", "note", "user__username")
