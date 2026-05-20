from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone


class Task(models.Model):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    PRIORITY_CHOICES = [(HIGH, "High"), (MEDIUM, "Medium"), (LOW, "Low")]

    PERSONAL = "personal"
    WORK = "work"
    STUDY = "study"
    HEALTH = "health"
    CATEGORY_CHOICES = [
        (PERSONAL, "Personal"),
        (WORK, "Work"),
        (STUDY, "Study"),
        (HEALTH, "Health"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="tasks")
    title = models.CharField(max_length=180)
    description = models.TextField(blank=True)
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default=MEDIUM)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default=PERSONAL)
    due_at = models.DateTimeField(null=True, blank=True)
    reminder_at = models.DateTimeField(null=True, blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["completed", "due_at", "-created_at"]

    @property
    def is_overdue(self):
        return bool(self.due_at and not self.completed and self.due_at < timezone.now())

    def __str__(self):
        return self.title
