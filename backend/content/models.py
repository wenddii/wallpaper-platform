from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Day(models.Model):
    day_number = models.PositiveSmallIntegerField(
        unique=True,
        validators=[
            MinValueValidator(1),
            MaxValueValidator(30)
        ]
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Day {self.day_number}"

class Wallpaper(models.Model):
    day = models.ForeignKey(
        Day,
        related_name='wallpapers',
        on_delete=models.CASCADE
    )
    # Highlight: Fixed potential indentation/hidden character issues here
    image = models.ImageField(upload_to="wallpapers/")
    title = models.CharField(max_length=255)
    order = models.PositiveSmallIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order']
        # Best Practice: Prevent duplicate ordering values for the same day
        unique_together = ['day', 'order']

    def __str__(self):
        return self.title
    
class Note(models.Model):
    day = models.ForeignKey(
        Day, 
        related_name='notes', 
        on_delete=models.CASCADE
    )
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        # Fix: Changed self.day to self.day.day_number (or string representation)
        return f"Note for Day {self.day.day_number}"
    
class AppConfig(models.Model):
    content_version = models.PositiveIntegerField(default=1)
    updated_at = models.DateTimeField(auto_now=True)