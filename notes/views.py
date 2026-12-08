from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import NoteForm, SignupForm
from .models import Note


def signup(request):
    form = SignupForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect("home")
    return render(request, "notes/signup.html", {"form": form})


@login_required
def home(request):
    q = request.GET.get("q", "")
    notes = Note.objects.filter(user=request.user)
    if q:
        notes = notes.filter(Q(title__icontains=q) | Q(body__icontains=q))
    return render(request, "notes/home.html", {"notes": notes, "q": q})


@login_required
def edit(request, pk=None):
    note = get_object_or_404(Note, pk=pk, user=request.user) if pk else Note(user=request.user)
    form = NoteForm(request.POST or None, instance=note)
    if form.is_valid():
        form.save()
        return redirect("home")
    return render(request, "notes/form.html", {"form": form})


@login_required
@require_POST
def pin(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    note.pinned = not note.pinned
    note.save(update_fields=["pinned"])
    return redirect("home")


@login_required
@require_POST
def delete(request, pk):
    get_object_or_404(Note, pk=pk, user=request.user).delete()
    return redirect("home")
