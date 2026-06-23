from django.contrib import admin
from .models import Day, Wallpaper, Note

admin.site.register(Wallpaper)
admin.site.register(Note)
admin.site.register(Day)