from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import CalendarEventForm


@login_required
def event_create(request):
    form = CalendarEventForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        event = form.save(commit=False)
        event.user = request.user
        event.save()
        messages.success(request, "Calendar event added.")
        return redirect("dashboard")
    return render(request, "tasks/task_form.html", {"form": form, "title": "Add event"})
