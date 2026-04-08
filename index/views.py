from datetime import datetime
from django.contrib.auth import get_user_model
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, HttpRequest, HttpResponseBadRequest
from . import models
from django.db.models import Count
from django.core.mail import send_mail
from django.conf import settings
from django.core.exceptions import ValidationError
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache

# Create your views here.

def index_passager (request) :
    User = get_user_model()
    data = {
        'nom' : models.nom.objects.all(),
        'profile' : models.Profile.objects.all(),
        'email' : models.email.objects.all(),
        'cv' : models.cv.objects.all(),
        'comp' : models.skill.objects.all(),
        'aboutme' : models.about_me.objects.all(),
        'service' : models.service.objects.all(),
        'reseau_social' : models.reseau_social.objects.all(),
        'localisation' : models.localisation.objects.all(),
        'telephone' : models.phone.objects.all(),
        'cover_2' : models.photo_cover_2.objects.all(),
        'cover' : models.photo_cover.objects.all(),
        'PP' : models.photo_profile.objects.all(),
        'message' : models.message.objects.order_by('-id')[:5],
        'GIT' : models.contact_GIT.objects.all(),
        'categorie' : models.port_categorie.objects.all(),
        'carte' : models.port_carte.objects.order_by('-id')[:6],
        'carte_blog' : models.carte_blog.objects.order_by('-id')[:6],
        
        'total_image' : models.port_carte.objects.aggregate(total_carte=Count('id'))['total_carte'],
        'total_projet' : models.carte_blog.objects.aggregate(total_carte=Count('id'))['total_carte'],
        'total_jaime' : models.Like.objects.aggregate(total_carte=Count('id')),
        'total_user': User.objects.count()*2,
        }
    return render (request, 'index_continuer.html', data)



def affichage_carte_single_continuer(request, carte_id):
    carte = get_object_or_404(models.carte_blog, id=carte_id)

    commentaires = models.commentaire.objects.filter(carte_blog=carte)
    pro_pho = models.photo_profile.objects.all()
    nom = models.nom.objects.all(),
    my_replies = models.reply_commentaire.objects.filter(commentaire__in=commentaires)
    nbr_message = models.commentaire.objects.aggregate(total_message=Count('carte_blog'))['total_message']
    post = models.carte_blog.objects.all()
    tags = models.tags.objects.filter(carte_blog=carte)
    
    context = {
        'carte': carte,
        'PP': pro_pho,
        'nom' : nom,
        'commentaires': commentaires,
        'nbr_message': nbr_message,
        'my_replies': my_replies,
        'post': post,
        'tags': tags,
        }

    return render(request, 'blog-single_continuer.html', context)


def portfolio_continuer (request) :
    data = {
        'carte' : models.port_carte.objects.all(),
        'cover' : models.photo_cover.objects.all(),
    }
    return render(request, 'portfolio_continuer.html', data)














@never_cache
@login_required
def index (request) :
    User = get_user_model()
    data = {
        'nom' : models.nom.objects.all(),
        'profile' : models.Profile.objects.all(),
        'email' : models.email.objects.all(),
        'cv' : models.cv.objects.all(),
        'comp' : models.skill.objects.all(),
        'aboutme' : models.about_me.objects.all(),
        'service' : models.service.objects.all(),
        'reseau_social' : models.reseau_social.objects.all(),
        'localisation' : models.localisation.objects.all(),
        'telephone' : models.phone.objects.all(),
        'cover_2' : models.photo_cover_2.objects.all(),
        'cover' : models.photo_cover.objects.all(),
        'PP' : models.photo_profile.objects.all(),
        'message' : models.message.objects.order_by('-id')[:5],
        'GIT' : models.contact_GIT.objects.all(),
        'categorie' : models.port_categorie.objects.all(),
        'carte' : models.port_carte.objects.order_by('-id')[:6],
        'carte_blog' : models.carte_blog.objects.order_by('-id')[:6],
        
        'total_image' : models.port_carte.objects.aggregate(total_carte=Count('id'))['total_carte'],
        'total_projet' : models.carte_blog.objects.aggregate(total_carte=Count('id'))['total_carte'],
        'total_jaime' : models.Like.objects.all(),
        'total_user': User.objects.count()*2,

        }
    return render (request, 'index.html', data)


@never_cache
@login_required
def message(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        user = request.user
        nom = f"{user.nom} {user.prenom}"
        mail = user.email
        image = user.profile_image.url
        subject = request.POST.get('subject')
        message_text = request.POST.get('message')
        action = request.POST.get('action')
        

        textme = models.message(
            user = user,
            nom=nom,
            email=mail,
            image = image,
            subject=subject,
            message=message_text,
            action = action,
        )
        
        textme.save()

        current_hour = datetime.now().hour
        if current_hour < 12:
            bon = 'Bonjour'
        else:
            bon = 'Bonsoir'

        send_mail(
            'Confirmation de votre message',
            f'{bon} Mr/Mme ,\n\nMerci pour votre message ! \n\nJe vous réponds dès que possible.',
            settings.DEFAULT_FROM_EMAIL,
            [mail],
            fail_silently=False,
        )
        return redirect('index')

    return redirect('index')


@never_cache
@login_required
def affichage_carte_single(request, carte_id):
    carte = get_object_or_404(models.carte_blog, id=carte_id)

    # Vérifiez si l'utilisateur a déjà aimé la carte
    user_like_exists = models.Like.objects.filter(user=request.user, post=carte).exists() if request.user.is_authenticated else False

    # Gestion des likes si la méthode est POST
    if request.method == 'POST':
        # Gestion des likes
        if 'like' in request.POST:  # Vérifiez si c'est un like
            if not user_like_exists:
                # Crée un nouveau like
                models.Like.objects.create(user=request.user, post=carte)
                carte.likes += 1  # Incrémente le compteur de likes
            else:
                # Supprime le like existant
                like = models.Like.objects.get(user=request.user, post=carte)
                like.delete()  # Supprime le like
                carte.likes -= 1  # Décrémente le compteur de likes
            carte.save()  # Enregistrez les modifications
            return redirect('affichage_carte_single', carte_id=carte.id)

# Récupération des commentaires
    commentaires = models.commentaire.objects.filter(carte_blog=carte)
    pro_pho = models.photo_profile.objects.all()
    user = request.user
    nom = models.nom.objects.all(),
    my_replies = models.reply_commentaire.objects.filter(commentaire__in=commentaires)
    nbr_message = models.commentaire.objects.aggregate(total_message=Count('carte_blog'))['total_message']
    post = models.carte_blog.objects.all()
    cartes = models.carte_blog.objects.all()
    tags = models.tags.objects.filter(carte_blog=carte)
    
    context = {
        'user': user,
        'carte': carte,
        'PP': pro_pho,
        'nom' : nom,
        'commentaires': commentaires,
        'nbr_message': nbr_message,
        'my_replies': my_replies,
        'post': post,
        'cartes': cartes,
        'user_like_exists': user_like_exists,  # Ajout de la vérification de like
        'tags': tags,
        }

    return render(request, 'blog-single.html', context)
        

@never_cache
@login_required
def ajouter_commentaire(request, carte_id):
    user = request.user
    if request.method == 'POST':
        try:
            carte = get_object_or_404(models.carte_blog, id=carte_id)
        except ValidationError:
            return render(request, 'blog-single.html', {'error': 'ID invalide.'})

        nom = f"{user.nom} {user.prenom}"
        mail = user.email
        image = user.profile_image.url
        commentaire_text = request.POST.get('textMessage')

        if not nom or not mail or not commentaire_text:
            return HttpResponseBadRequest("Tous les champs doivent être remplis.")

        commentaire_obj = models.commentaire(
            user = user,
            carte_blog = carte,
            nom=nom,
            mail=mail,
            image = image,
            commentaire=commentaire_text
        )
        commentaire_obj.save()

        return redirect('affichage_carte_single', carte_id=carte_id)
    else:
        return HttpResponseBadRequest("Méthode non autorisée.")

def portfolio (request) :
    data = {
        'carte' : models.port_carte.objects.all(),
        'cover' : models.photo_cover.objects.all(),
    }
    return render(request, 'portfolio.html', data)


@never_cache
@login_required
def supprimer(request, carte_id):
    user = request.user
    if request.method == 'POST':
        comment_id = request.POST.get('comment_id')

        carte = get_object_or_404(models.commentaire, id=comment_id, carte_blog_id=carte_id)

        nouvelle_comm_sup = models.commentaire_sup.objects.create(
            user=carte.user.username,
            id_message=carte.id,
            carte_blog=carte.carte_blog.id,
            mail=carte.mail,
            nom=carte.nom,
            image=carte.image,
            commentaire=carte.commentaire,
            date_enregistrement=carte.date_enregistrement,
        )

        carte.delete()

        return redirect('affichage_carte_single', carte_id=carte_id)

    return HttpResponse(status=400)
