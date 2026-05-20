from django.urls import path

from . import views

urlpatterns = [
    path("add/", views.reminder_create, name="reminder_create"),
    path("<int:pk>/dismiss/", views.reminder_dismiss, name="reminder_dismiss"),
]
