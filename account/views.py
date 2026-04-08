import random
import os
from django.contrib.auth import logout, login
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.core.files import File
from django.core.files.storage import default_storage
from django.conf import settings
from .models import User
from django.contrib import messages
from django.core.exceptions import ObjectDoesNotExist

def decision(request):
    if request.method == 'POST':
        decision = request.POST.get('decision')
        if decision == 'identifier':

            return redirect('autentification')
        elif decision == 'Continuer':

            return redirect('index_passager')

    return render(request, 'decision.html')



def autentification(request):
    if request.method == 'POST':
        nom = request.POST.get('Nom')
        prenom = request.POST.get('prenom')
        email = request.POST.get('email')
        profile_image = request.FILES.get('profile_image')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Cet email est déjà utilisé. Veuillez en choisir un autre.')
            return render(request, 'auth-login-basic.html')


        # Générer un mot de passe aléatoire
        password = str(random.randint(100000, 999999))

        # Vérifier si une image de profil est fournie
        if not profile_image:
            # Chemin vers l'image par défaut
            default_image_path = os.path.join(settings.MEDIA_ROOT, 'profile', 'unknow.JPG')
            try:
                with open(default_image_path, 'rb') as f:
                    profile_image = default_storage.save('profile/unknow.JPG', File(f))
            except FileNotFoundError:
                messages.error(request, f"L'image par défaut n'a pas été trouvée : {default_image_path}")
                return render(request, 'auth-login-basic.html')  # Afficher une erreur dans le template

        # Créer l'utilisateur
        user = User.objects.create_user(
            username=email,  # Utilisez l'email comme username
            email=email,
            nom = nom,
            password=password,
            prenom=prenom,
            profile_image=profile_image,
            valideur = password,
        )
        login(request, user)
        
        request.session['username'] = user.username
        # Authentifier l'utilisateur
        
        # Envoyer le mot de passe par email
        send_mail(
            'Votre mot de passe',
            f'Bonjour {nom} {prenom},\n\nVotre code dactivation est : {password}',
            settings.DEFAULT_FROM_EMAIL,
            [email],
        )

        return redirect('verif2step') 
    return render(request, 'auth-login-basic.html')



def verif2step(request):
    username = request.session.get('username')
    if request.method == 'POST':
        # Vérifiez si l'utilisateur est authentifié
        if not request.user.is_authenticated:
            messages.error(request, 'Vous devez être connecté pour accéder à cette page.')
            return redirect('autentification')

        # Récupérer les valeurs des inputs OTP
        otp_parts = [
            request.POST.get('otp1'),
            request.POST.get('otp2'),
            request.POST.get('otp3'),
            request.POST.get('otp4'),
            request.POST.get('otp5'),
            request.POST.get('otp6')
        ]

        # Vérification de la validité de l'OTP
        if any(part is None or len(part) != 1 for part in otp_parts):
            messages.error(request, 'Veuillez entrer un OTP valide.')
            return render(request, 'auth-two-steps-basic.html', {'otp_parts': otp_parts})

        # Combiner les OTP en une seule chaîne
        otp = ''.join(otp_parts)

        # Récupérer l'username de la session
        
        
        if username is None:
            messages.error(request, 'Aucune session utilisateur active.')
            return redirect('autentification')

        try:
            user = User.objects.get(username=username)
            if user.valideur == otp:
                # Validez l'utilisateur
                user.is_active = True
                user.save()
                login(request, user)  # Connectez l'utilisateur
                messages.success(request, 'Identité vérifiée avec succès.')
                return redirect('index')  # Remplacez 'index' par la vue souhaitée
            else:
                messages.error(request, 'Code incorrect. Veuillez réessayer.')
                return render(request, 'auth-two-steps-basic.html', {'otp_parts': otp_parts})
        except User.DoesNotExist:
            messages.error(request, 'Utilisateur non trouvé.')
            return render(request, 'auth-login-basic.html', {'otp_parts': otp_parts})

    return render(request, 'auth-two-steps-basic.html', {'username': username})  # Redirection par défaut pour les méthodes autres que POST



def code_acces (request) :
    if request.method == 'POST':
        # Récupérer les valeurs des inputs OTP
        otp_parts = [
            request.POST.get('otp1'),
            request.POST.get('otp2'),
            request.POST.get('otp3'),
            request.POST.get('otp4'),
            request.POST.get('otp5'),
            request.POST.get('otp6')
        ]
        
        otp = ''.join(otp_parts)
        
        if any(part is None or len(part) != 1 for part in otp_parts):
            messages.error(request, 'Veuillez entrer un OTP valide.')
            return render(request, 'code_acces.html', {'otp_parts': otp_parts})
        
        
        try:
            user = User.objects.get(valideur=otp)  # Rechercher l'utilisateur avec le valideur
            
            login(request, user)  # Connecter l'utilisateur
            return redirect('index')  # Rediriger vers la page d'accueil ou une autre page
        except User.DoesNotExist:
            messages.error(request, 'OTP incorrect. Veuillez réessayer.')  # Message d'erreur
            return render (request, 'code_acces.html')
    return render (request, 'code_acces.html')  # Redirection par défaut pour les méthodes autres que POST




def user_logout(request):
    logout(request)  # Déconnexion de l'utilisateur
    return redirect('decision')