from django.urls import path

from . import views

urlpatterns = [
    path("event/add/", views.event_create, name="event_create"),
]
