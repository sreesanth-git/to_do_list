from django import forms

from .models import Task


class DateTimeInput(forms.DateTimeInput):
    input_type = "datetime-local"


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title", "description", "priority", "category", "due_at", "reminder_at"]
        widgets = {
            "due_at": DateTimeInput(),
            "reminder_at": DateTimeInput(),
            "description": forms.Textarea(attrs={"rows": 3}),
        }
