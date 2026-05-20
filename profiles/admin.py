from django.contrib import admin

from .models import FavoritePerson, Hobby, SpecialDay, UserProfile


admin.site.register(UserProfile)
admin.site.register(Hobby)
admin.site.register(FavoritePerson)
admin.site.register(SpecialDay)
