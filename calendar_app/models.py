from django.contrib.auth.models import User
from django.db import models


class CalendarEvent(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="calendar_events")
    title = models.CharField(max_length=180)
    date = models.DateField()
    start_time = models.TimeField(null=True, blank=True)
    note = models.TextField(blank=True)

    class Meta:
        ordering = ["date", "start_time"]

    def __str__(self):
        return self.title
