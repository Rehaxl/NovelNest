from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    location = models.CharField(max_length=100, default='Pune')
    favorite_novel = models.CharField(max_length=200, blank=True)
    favorite_writer = models.CharField(max_length=200, blank=True)
    books_read = models.TextField(blank=True)
    currently_reading = models.TextField(blank=True)
    personal_collection = models.TextField(blank=True)
    books_available_for_swapping = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)

    def __str__(self):
        return self.username
