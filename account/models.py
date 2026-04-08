from django.db import models
from django.contrib.auth.models import AbstractUser
from PIL import Image, ImageOps

def resize_image(image, size):
    img = Image.open(image)
    img = ImageOps.fit(img, size, Image.LANCZOS)
    img.save(image.path)

class User(AbstractUser):
    prenom = models.CharField(max_length=30)
    nom = models.CharField(max_length=30)
    profile_image = models.ImageField(upload_to='profile_images/', blank=True, null=True)
    valideur = models.CharField(max_length=6)
    
    def __str__(self):
        return self.username or "Default string"
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.profile_image:
            resize_image(self.profile_image, (220, 220))