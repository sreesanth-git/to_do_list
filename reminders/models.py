from django.contrib.auth.models import User
from django.db import models


class Reminder(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reminders")
    task = models.ForeignKey("tasks.Task", on_delete=models.CASCADE, related_name="reminders", null=True, blank=True)
    title = models.CharField(max_length=180)
    message = models.TextField(blank=True)
    remind_at = models.DateTimeField()
    dismissed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["remind_at"]

    def __str__(self):
        return self.title
