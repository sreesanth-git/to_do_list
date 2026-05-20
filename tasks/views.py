from datetime import timedelta

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from notes.forms import NoteForm
from notes.models import Note
from profiles.models import FavoritePerson, Hobby, SpecialDay, UserProfile
from reminders.models import Reminder

from .forms import TaskForm
from .models import Task

QUOTES = [
    "Small steps still move the whole mountain.",
    "Clarity turns effort into momentum.",
    "Finish one honest task, then take the next.",
    "A calm list makes a sharper day.",
]


def _week_window():
    today = timezone.localdate()
    start = today - timedelta(days=today.weekday())
    return [start + timedelta(days=i) for i in range(7)]


@login_required
def dashboard(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    now = timezone.now()
    today = timezone.localdate()
    week = _week_window()
    tasks = Task.objects.filter(user=request.user)
    completed_count = tasks.filter(completed=True).count()
    total_count = tasks.count()
    week_tasks = tasks.filter(due_at__date__range=(week[0], week[-1]))
    week_total = week_tasks.count()
    week_done = week_tasks.filter(completed=True).count()
    week_progress = int((week_done / week_total) * 100) if week_total else 0
    weekly_days = [
        {
            "date": day,
            "items": tasks.filter(due_at__date=day)[:4],
            "is_today": day == today,
        }
        for day in week
    ]
    context = {
        "profile": profile,
        "greeting": _greeting(now, request.user),
        "today_tasks": tasks.filter(due_at__date=today)[:6],
        "pending_tasks": tasks.filter(completed=False)[:8],
        "completed_tasks": tasks.filter(completed=True)[:6],
        "overdue_tasks": tasks.filter(completed=False, due_at__lt=now)[:5],
        "upcoming_reminders": Reminder.objects.filter(user=request.user, dismissed=False, remind_at__gte=now).order_by("remind_at")[:5],
        "favorite_birthdays": FavoritePerson.objects.filter(user=request.user).order_by("birthday")[:4],
        "special_days": SpecialDay.objects.filter(user=request.user).order_by("date")[:4],
        "hobbies": Hobby.objects.filter(user=request.user)[:6],
        "notes": Note.objects.filter(user=request.user)[:4],
        "note_form": NoteForm(),
        "weekly_days": weekly_days,
        "quote": QUOTES[today.toordinal() % len(QUOTES)],
        "total_count": total_count,
        "completed_count": completed_count,
        "pending_count": tasks.filter(completed=False).count(),
        "week_progress": week_progress,
    }
    return render(request, "tasks/dashboard.html", context)


def _greeting(now, user):
    hour = timezone.localtime(now).hour
    name = user.first_name or user.username
    if hour < 12:
        return f"Good Morning, {name}"
    if hour < 17:
        return f"Good Afternoon, {name}"
    return f"Good Evening, {name}"


@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user)
    query = request.GET.get("q", "").strip()
    status = request.GET.get("status", "")
    priority = request.GET.get("priority", "")
    category = request.GET.get("category", "")
    if query:
        tasks = tasks.filter(Q(title__icontains=query) | Q(description__icontains=query))
    if status == "completed":
        tasks = tasks.filter(completed=True)
    elif status == "pending":
        tasks = tasks.filter(completed=False)
    if priority:
        tasks = tasks.filter(priority=priority)
    if category:
        tasks = tasks.filter(category=category)
    return render(request, "tasks/task_list.html", {"tasks": tasks, "form": TaskForm(), "query": query})


@login_required
def task_create(request):
    initial = {}
    if request.GET.get("date"):
        initial["due_at"] = f"{request.GET['date']}T09:00"
    form = TaskForm(request.POST or None, initial=initial)
    if request.method == "POST" and form.is_valid():
        task = form.save(commit=False)
        task.user = request.user
        task.save()
        if task.reminder_at:
            Reminder.objects.create(user=request.user, task=task, title=task.title, remind_at=task.reminder_at)
        messages.success(request, "Task added.")
        return redirect("task_list")
    return render(request, "tasks/task_form.html", {"form": form, "title": "Add task"})


@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    form = TaskForm(request.POST or None, instance=task)
    if request.method == "POST" and form.is_valid():
        task = form.save()
        if task.reminder_at:
            Reminder.objects.update_or_create(
                user=request.user,
                task=task,
                defaults={"title": task.title, "remind_at": task.reminder_at, "dismissed": False},
            )
        messages.success(request, "Task updated.")
        return redirect("task_list")
    return render(request, "tasks/task_form.html", {"form": form, "title": "Edit task"})


@login_required
@require_POST
def task_delete(request, pk):
    get_object_or_404(Task, pk=pk, user=request.user).delete()
    messages.info(request, "Task deleted.")
    return redirect("task_list")


@login_required
@require_POST
def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    task.completed = not task.completed
    task.save(update_fields=["completed", "updated_at"])
    return JsonResponse({"completed": task.completed})


@login_required
def due_reminders_api(request):
    now = timezone.now()
    task_reminders = Task.objects.filter(user=request.user, completed=False, reminder_at__lte=now).order_by("reminder_at")[:5]
    manual_reminders = Reminder.objects.filter(user=request.user, dismissed=False, remind_at__lte=now).order_by("remind_at")[:5]
    data = [
        {"title": item.title, "time": timezone.localtime(item.reminder_at).strftime("%I:%M %p"), "kind": "Task"}
        for item in task_reminders
    ]
    data += [
        {"title": item.title, "time": timezone.localtime(item.remind_at).strftime("%I:%M %p"), "kind": "Reminder"}
        for item in manual_reminders
    ]
    return JsonResponse({"reminders": data[:6]})
