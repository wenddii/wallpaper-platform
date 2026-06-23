from rest_framework import serializers
from .models import Day, Wallpaper, Note

class walpaperSerializer(serializers.ModelSerializer):
    class Meta:
        model = Wallpaper
        fields = ['id','image', 'title', 'order']

class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = ['id', 'content']

class DaySerializer(serializers.ModelSerializer):
    wallpapers = walpaperSerializer(many=True, read_only=True)
    notes = NoteSerializer(many=True, read_only=True)

    class Meta:
        model = Day
        fields = ['id', 'day_number', 'wallpapers', 'notes']

from rest_framework import serializers
from .models import AppConfig


class AppConfigSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppConfig
        fields = [
            "content_version",
            "updated_at",
        ]