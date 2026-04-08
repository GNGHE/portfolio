from django.conf import settings
from django.contrib.auth.models import User
from django.db import models
import os
import uuid
from PIL import Image, ImageOps

# Create your models here.


class cv (models.Model) :
    cv = models.FileField(upload_to='CV', max_length=200)


class photo_cover (models.Model) :
    image_cover = models.ImageField(upload_to= 'cover', height_field=None, width_field=None, max_length=None)
    date_enregistrement = models.DateField(auto_now_add=True)

    def __str__(self) -> str:
        return self.image_cover.url


class photo_cover_2 (models.Model) :
    autre_cover = models.ImageField(upload_to= 'cover', height_field=None, width_field=None, max_length=None)
    date_enregistrement = models.DateField(auto_now_add=True)

    def __str__(self) -> str:
        return self.autre_cover.url
    

class photo_profile (models.Model) :
    image_profile = models.ImageField(upload_to= 'profile', height_field=None, width_field=None, max_length=None)
    date_enregistrement = models.DateField(auto_now_add=True)

    def __str__(self) -> str:
        return self.image_profile.url


class nom (models.Model) :
    mon_nom = models.CharField(max_length=20)
    date_enregistrement = models.DateField(auto_now_add=True)

    def __str__(self) -> str:
        return self.mon_nom


class Profile (models.Model) :
    profile = models.CharField(max_length=50)
    date_enregistrement = models.DateField(auto_now_add=True)

    def __str__(self) -> str:
        return self.profile
    
    
class service (models.Model) :
    classe_ion = models.CharField(max_length=100)
    titre = models.CharField(max_length=100)
    description = models.TextField()
    date_enregistrement = models.DateField(auto_now_add=True)

    def __str__(self) -> str:
        return self.titre
    

class email (models.Model) :
    email = models.EmailField()
    date_enregistrement = models.DateField(auto_now_add=True)

    def __str__(self) -> str:
        return self.email
    

class phone (models.Model) :
    id_tel = models.IntegerField(default=None)
    num = models.CharField(max_length=10)
    date_enregistrement = models.DateField(auto_now_add=True)

    def __str__(self) -> str:
        return self.num


class skill (models.Model) :
    competence = models.CharField(max_length=50)
    pourcentage = models.PositiveIntegerField(blank=True, null=True)
    date_enregistrement = models.DateField(auto_now_add=True)

    def __str__(self) -> str:
        return self.competence
    

class about_me (models.Model) :
    about_me = models.TextField()
    date_enregistrement = models.DateField(auto_now_add=True)

    def __str__(self) -> str:
        return self.about_me[:50]


class reseau_social (models.Model) :
    nom = models.CharField(max_length=20)
    lien = models.URLField(max_length=200)
    date_enregistrement = models.DateField(auto_now_add=True)

    def __str__(self) -> str:
        return self.nom


class localisation (models.Model) :
    localisation = models.CharField(max_length=50)
    date_enregistrement = models.DateField(auto_now_add=True)

    def __str__(self) -> str:
        return self.localisation


class message (models.Model) :
    nom =  models.CharField(max_length=50)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    email = models.EmailField(max_length=254)
    image = models.URLField(max_length=250, blank=True)
    subject = models.CharField(max_length=20)
    message = models.TextField()
    action = models.CharField(max_length=20)
    date_enregistrement = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.message[:50]
        

class contact_GIT (models.Model) :
    get_in_touch = models.TextField()
    date_enregistrement = models.DateTimeField(auto_now_add=True)
    
    def __str__(self) -> str:
        return self.get_in_touch[:10]
    

class port_categorie (models.Model) :
    categorie = models.CharField(max_length=20)
    date_enregistrement = models.DateField(auto_now_add=True)

    def __str__(self) -> str:
        return self.categorie


class port_carte (models.Model) :
    categorie = models.ForeignKey(port_categorie, on_delete=models.CASCADE)
    titre = models.CharField(max_length=30)
    image = models.ImageField(upload_to='portfolio', height_field=None, width_field=None, max_length=None)
    date_enregistrement = models.DateField(auto_now=False)
    date = models.DateField(auto_now_add=True) 

    def __str__(self) -> str:
        return self.titre
    class Meta:
        ordering = ['date_enregistrement']
    

class carte_blog(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    categorie = models.ForeignKey('skill', on_delete=models.CASCADE)
    titre = models.CharField(max_length=100)
    image = models.ImageField(upload_to='blog', height_field=None, width_field=None, max_length=None)
    cooperateur = models.CharField(max_length=20, blank=True, null=True)
    description = models.TextField()
    url = models.URLField(max_length=200, blank=True, default=None)
    quote = models.TextField(blank=True, null=True)
    likes = models.PositiveIntegerField(default=0)
    date_enregistrement = models.DateField(auto_now_add=True)

    def __str__(self):
        return str(self.titre)


class tags (models.Model) :
    carte_blog = models.ForeignKey(carte_blog, on_delete=models.CASCADE)
    tags_name = models.CharField(max_length=30)
    date_enregistrement = models.DateField(auto_now_add=True)

    def __str__(self) -> str:
        return self.tags_name
    class Meta:
        ordering = ['carte_blog']


class commentaire(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    carte_blog = models.ForeignKey(carte_blog, on_delete=models.CASCADE)
    nom = models.CharField(max_length=50)
    image = models.URLField(max_length=250, blank=True)
    mail = models.EmailField()
    commentaire = models.TextField()
    date_enregistrement = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.commentaire[:50]
    
    
class commentaire_sup(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    id_message =  models.UUIDField(default=uuid.uuid4, editable=False)
    user =  models.CharField(max_length=100)
    carte_blog =  models.CharField(max_length=100)
    nom = models.CharField(max_length=50)
    image = models.CharField(max_length=100)
    mail = models.CharField(max_length=100)
    commentaire = models.TextField()
    date_enregistrement = models.CharField(max_length=50)
    date_sup = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.commentaire[:50]
    
    
class reply_commentaire (models.Model) :
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    commentaire = models.ForeignKey(commentaire, on_delete=models.CASCADE)
    reply = models.TextField()
    date_enregistrement = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.reply[:50]
    
    

class Like(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    post = models.ForeignKey(carte_blog, on_delete=models.CASCADE)
    date_enregistrement = models.DateField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'post')