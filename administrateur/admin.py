# vim: set fileencoding=utf-8 :
from django.contrib import admin

import index.models as models


class cvAdmin(admin.ModelAdmin):

    list_display = ('id', 'cv')
    list_filter = ('id', 'cv')


class photo_coverAdmin(admin.ModelAdmin):

    list_display = ('id', 'image_cover', 'date_enregistrement')
    list_filter = ('date_enregistrement', 'id', 'image_cover')


class photo_cover_2Admin(admin.ModelAdmin):

    list_display = ('id', 'autre_cover', 'date_enregistrement')
    list_filter = ('date_enregistrement', 'id', 'autre_cover')


class photo_profileAdmin(admin.ModelAdmin):

    list_display = ('id', 'image_profile', 'date_enregistrement')
    list_filter = ('date_enregistrement', 'id', 'image_profile')


class nomAdmin(admin.ModelAdmin):

    list_display = ('id', 'mon_nom', 'date_enregistrement')
    list_filter = ('date_enregistrement', 'id', 'mon_nom')


class ProfileAdmin(admin.ModelAdmin):

    list_display = ('id', 'profile', 'date_enregistrement')
    list_filter = ('date_enregistrement', 'id', 'profile')


class serviceAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'classe_ion',
        'titre',
        'description',
        'date_enregistrement',
    )
    list_filter = (
        'date_enregistrement',
        'id',
        'classe_ion',
        'titre',
        'description',
    )


class emailAdmin(admin.ModelAdmin):

    list_display = ('id', 'email', 'date_enregistrement')
    list_filter = ('date_enregistrement', 'id', 'email')


class phoneAdmin(admin.ModelAdmin):

    list_display = ('id', 'id_tel', 'num', 'date_enregistrement')
    list_filter = ('date_enregistrement', 'id', 'id_tel', 'num')


class skillAdmin(admin.ModelAdmin):

    list_display = ('id', 'competence', 'pourcentage', 'date_enregistrement')
    list_filter = ('date_enregistrement', 'id', 'competence', 'pourcentage')


class about_meAdmin(admin.ModelAdmin):

    list_display = ('id', 'about_me', 'date_enregistrement')
    list_filter = ('date_enregistrement', 'id', 'about_me')


class reseau_socialAdmin(admin.ModelAdmin):

    list_display = ('id', 'nom', 'lien', 'date_enregistrement')
    list_filter = ('date_enregistrement', 'id', 'nom', 'lien')


class localisationAdmin(admin.ModelAdmin):

    list_display = ('id', 'localisation', 'date_enregistrement')
    list_filter = ('date_enregistrement', 'id', 'localisation')


class messageAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'nom',
        'user',
        'email',
        'image',
        'subject',
        'message',
        'action',
        'date_enregistrement',
    )
    list_filter = (
        'user',
        'date_enregistrement',
        'id',
        'nom',
        'email',
        'image',
        'subject',
        'message',
        'action',
    )


class contact_GITAdmin(admin.ModelAdmin):

    list_display = ('id', 'get_in_touch', 'date_enregistrement')
    list_filter = ('date_enregistrement', 'id', 'get_in_touch')


class port_categorieAdmin(admin.ModelAdmin):

    list_display = ('id', 'categorie', 'date_enregistrement')
    list_filter = ('date_enregistrement', 'id', 'categorie')


class port_carteAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'categorie',
        'titre',
        'image',
        'date_enregistrement',
        'date',
    )
    list_filter = (
        'categorie',
        'date_enregistrement',
        'date',
        'id',
        'titre',
        'image',
    )


class carte_blogAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'categorie',
        'titre',
        'image',
        'cooperateur',
        'description',
        'url',
        'quote',
        'likes',
        'date_enregistrement',
    )
    list_filter = (
        'categorie',
        'date_enregistrement',
        'id',
        'titre',
        'image',
        'cooperateur',
        'description',
        'url',
        'quote',
        'likes',
    )


class tagsAdmin(admin.ModelAdmin):

    list_display = ('id', 'carte_blog', 'tags_name', 'date_enregistrement')
    list_filter = ('carte_blog', 'date_enregistrement', 'id', 'tags_name')


class commentaireAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'user',
        'carte_blog',
        'nom',
        'image',
        'mail',
        'commentaire',
        'date_enregistrement',
    )
    list_filter = (
        'user',
        'carte_blog',
        'date_enregistrement',
        'id',
        'nom',
        'image',
        'mail',
        'commentaire',
    )


class commentaire_supAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'id_message',
        'user',
        'carte_blog',
        'nom',
        'image',
        'mail',
        'commentaire',
        'date_enregistrement',
        'date_sup',
    )
    list_filter = (
        'date_sup',
        'id',
        'id_message',
        'user',
        'carte_blog',
        'nom',
        'image',
        'mail',
        'commentaire',
        'date_enregistrement',
    )


class reply_commentaireAdmin(admin.ModelAdmin):

    list_display = ('id', 'commentaire', 'reply', 'date_enregistrement')
    list_filter = ('commentaire', 'date_enregistrement', 'id', 'reply')


class LikeAdmin(admin.ModelAdmin):

    list_display = ('id', 'user', 'post', 'date_enregistrement')
    list_filter = ('user', 'post', 'date_enregistrement', 'id')


def _register(model, admin_class):
    admin.site.register(model, admin_class)


_register(models.cv, cvAdmin)
_register(models.photo_cover, photo_coverAdmin)
_register(models.photo_cover_2, photo_cover_2Admin)
_register(models.photo_profile, photo_profileAdmin)
_register(models.nom, nomAdmin)
_register(models.Profile, ProfileAdmin)
_register(models.service, serviceAdmin)
_register(models.email, emailAdmin)
_register(models.phone, phoneAdmin)
_register(models.skill, skillAdmin)
_register(models.about_me, about_meAdmin)
_register(models.reseau_social, reseau_socialAdmin)
_register(models.localisation, localisationAdmin)
_register(models.message, messageAdmin)
_register(models.contact_GIT, contact_GITAdmin)
_register(models.port_categorie, port_categorieAdmin)
_register(models.port_carte, port_carteAdmin)
_register(models.carte_blog, carte_blogAdmin)
_register(models.tags, tagsAdmin)
_register(models.commentaire, commentaireAdmin)
_register(models.commentaire_sup, commentaire_supAdmin)
_register(models.reply_commentaire, reply_commentaireAdmin)
_register(models.Like, LikeAdmin)# vim: set fileencoding=utf-8 :
from django.contrib import admin

import account.models as models


class UserAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'password',
        'last_login',
        'is_superuser',
        'username',
        'first_name',
        'last_name',
        'email',
        'is_staff',
        'is_active',
        'date_joined',
        'prenom',
        'nom',
        'profile_image',
        'valideur',
    )
    list_filter = (
        'last_login',
        'is_superuser',
        'is_staff',
        'is_active',
        'date_joined',
        'id',
        'password',
        'username',
        'first_name',
        'last_name',
        'email',
        'prenom',
        'nom',
        'profile_image',
        'valideur',
    )
    raw_id_fields = ('groups',)


def _register(model, admin_class):
    admin.site.register(model, admin_class)


_register(models.User, UserAdmin)
