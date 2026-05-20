from django.urls import path

from . import views

urlpatterns = [
    path("", views.profile_view, name="profile"),
    path("hobby/add/", views.hobby_create, name="hobby_create"),
    path("person/add/", views.person_create, name="person_create"),
    path("special-day/add/", views.special_day_create, name="special_day_create"),
]
