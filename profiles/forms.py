from django import forms
from django.contrib.auth.models import User

from .models import FavoritePerson, Hobby, SpecialDay, UserProfile


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["first_name", "email"]


class ProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ["avatar", "theme", "bio"]


class HobbyForm(forms.ModelForm):
    class Meta:
        model = Hobby
        fields = ["name", "color"]
        widgets = {"color": forms.TextInput(attrs={"type": "color"})}


class FavoritePersonForm(forms.ModelForm):
    class Meta:
        model = FavoritePerson
        fields = ["name", "birthday", "relationship", "notes", "image"]
        widgets = {"birthday": forms.DateInput(attrs={"type": "date"}), "notes": forms.Textarea(attrs={"rows": 3})}


class SpecialDayForm(forms.ModelForm):
    class Meta:
        model = SpecialDay
        fields = ["title", "event_type", "date", "notes"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"}), "notes": forms.Textarea(attrs={"rows": 3})}
