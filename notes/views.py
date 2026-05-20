from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import NoteForm
from .models import Note


@login_required
def note_list(request):
    return render(request, "notes/note_list.html", {"notes": Note.objects.filter(user=request.user), "form": NoteForm()})


@login_required
def note_create(request):
    form = NoteForm(request.POST)
    if form.is_valid():
        note = form.save(commit=False)
        note.user = request.user
        note.save()
        messages.success(request, "Note saved.")
    return redirect(request.POST.get("next") or "note_list")


@login_required
def note_update(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    form = NoteForm(request.POST or None, instance=note)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Note updated.")
        return redirect("note_list")
    return render(request, "tasks/task_form.html", {"form": form, "title": "Edit note"})


@login_required
@require_POST
def note_delete(request, pk):
    get_object_or_404(Note, pk=pk, user=request.user).delete()
    messages.info(request, "Note deleted.")
    return redirect("note_list")
