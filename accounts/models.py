from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    # You can add additional fields here if needed
    niveau = models.CharField(max_length=50, blank=True, null=True)
    photo = models.ImageField(upload_to='profile_photos/', blank=True, null=True)
    filiere = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(unique=True)
    def __str__(self):
        return self.username
