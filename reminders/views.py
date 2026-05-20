from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import ReminderForm
from .models import Reminder


@login_required
def reminder_create(request):
    form = ReminderForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        reminder = form.save(commit=False)
        reminder.user = request.user
        reminder.save()
        messages.success(request, "Reminder saved.")
        return redirect("dashboard")
    return render(request, "tasks/task_form.html", {"form": form, "title": "Add reminder"})


@login_required
@require_POST
def reminder_dismiss(request, pk):
    reminder = get_object_or_404(Reminder, pk=pk, user=request.user)
    reminder.dismissed = True
    reminder.save(update_fields=["dismissed"])
    return redirect("dashboard")
