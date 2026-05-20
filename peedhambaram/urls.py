from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("tasks.urls")),
    path("accounts/", include("accounts.urls")),
    path("reminders/", include("reminders.urls")),
    path("calendar/", include("calendar_app.urls")),
    path("profile/", include("profiles.urls")),
    path("notes/", include("notes.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
