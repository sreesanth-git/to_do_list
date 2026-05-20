from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import FavoritePersonForm, HobbyForm, ProfileForm, SpecialDayForm, UserForm
from .models import FavoritePerson, Hobby, SpecialDay, UserProfile


@login_required
def profile_view(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    user_form = UserForm(request.POST or None, instance=request.user)
    profile_form = ProfileForm(request.POST or None, request.FILES or None, instance=profile)
    if request.method == "POST" and request.POST.get("form_kind") == "profile":
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, "Profile updated.")
            return redirect("profile")
    return render(
        request,
        "profiles/profile.html",
        {
            "profile": profile,
            "user_form": user_form,
            "profile_form": profile_form,
            "hobby_form": HobbyForm(),
            "person_form": FavoritePersonForm(),
            "special_day_form": SpecialDayForm(),
            "hobbies": Hobby.objects.filter(user=request.user),
            "people": FavoritePerson.objects.filter(user=request.user),
            "special_days": SpecialDay.objects.filter(user=request.user),
        },
    )


@login_required
def hobby_create(request):
    form = HobbyForm(request.POST)
    if form.is_valid():
        hobby = form.save(commit=False)
        hobby.user = request.user
        hobby.save()
        messages.success(request, "Hobby added.")
    return redirect("profile")


@login_required
def person_create(request):
    form = FavoritePersonForm(request.POST, request.FILES)
    if form.is_valid():
        person = form.save(commit=False)
        person.user = request.user
        person.save()
        messages.success(request, "Favorite person saved.")
    return redirect("profile")


@login_required
def special_day_create(request):
    form = SpecialDayForm(request.POST)
    if form.is_valid():
        special_day = form.save(commit=False)
        special_day.user = request.user
        special_day.save()
        messages.success(request, "Special day added.")
    return redirect("profile")
