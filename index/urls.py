"""
URL configuration for Portfolio project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.urls import path
from . import views

urlpatterns = [
    path('index_passager', views.index_passager, name='index_passager'),
    path('images_passager/', views.portfolio_continuer, name='portfolio_continuer'),
    path('blog_passager/<uuid:carte_id>/', views.affichage_carte_single_continuer, name='affichage_carte_single_continuer'),
    
    
    path('index', views.index, name='index'),
    path('message/', views.message, name='message'),
    path('blog/<uuid:carte_id>/', views.affichage_carte_single, name='affichage_carte_single'),
    path('blog/<uuid:carte_id>/commentaire/', views.ajouter_commentaire, name='ajouter_commentaire'),
    path('images/', views.portfolio, name='portfolio'),
    path('blog/<uuid:carte_id>/commentaire/supprimer/', views.supprimer, name='supprimer')
]
