from datetime import date

from django.contrib.auth.models import User
from django.db import models


class UserProfile(models.Model):
    LIGHT = "light"
    DARK = "dark"
    THEME_CHOICES = [(LIGHT, "Light"), (DARK, "Dark")]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="todo_profile")
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)
    theme = models.CharField(max_length=10, choices=THEME_CHOICES, default=LIGHT)
    bio = models.CharField(max_length=180, blank=True)

    def __str__(self):
        return self.user.username


class Hobby(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="hobbies")
    name = models.CharField(max_length=80)
    color = models.CharField(max_length=20, default="#7c3aed")

    class Meta:
        verbose_name_plural = "Hobbies"

    def __str__(self):
        return self.name


class FavoritePerson(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="favorite_people")
    name = models.CharField(max_length=120)
    birthday = models.DateField()
    relationship = models.CharField(max_length=80)
    notes = models.TextField(blank=True)
    image = models.ImageField(upload_to="people/", blank=True, null=True)

    @property
    def days_until_birthday(self):
        today = date.today()
        next_day = self.birthday.replace(year=today.year)
        if next_day < today:
            next_day = next_day.replace(year=today.year + 1)
        return (next_day - today).days

    def __str__(self):
        return self.name


class SpecialDay(models.Model):
    BIRTHDAY = "birthday"
    ANNIVERSARY = "anniversary"
    EVENT = "event"
    TYPE_CHOICES = [(BIRTHDAY, "Birthday"), (ANNIVERSARY, "Anniversary"), (EVENT, "Important event")]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="special_days")
    title = models.CharField(max_length=140)
    event_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default=EVENT)
    date = models.DateField()
    notes = models.TextField(blank=True)

    @property
    def countdown(self):
        today = date.today()
        next_day = self.date.replace(year=today.year)
        if next_day < today:
            next_day = next_day.replace(year=today.year + 1)
        return (next_day - today).days

    def __str__(self):
        return self.title
