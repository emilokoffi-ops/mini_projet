from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('cours/', views.liste_cours, name='liste_cours'),
    path('cours/creer/', views.creer_cours, name='creer_cours'),
    path('etudiants/', views.liste_etudiants, name='liste_etudiants'),
    path('etudiants/ajouter/', views.ajouter_etudiant, name='ajouter_etudiant'),
    path('appel/<int:cours_id>/', views.appel, name='appel'),
    path('cahier-texte/<int:cours_id>/', views.cahier_texte, name='cahier_texte'),
    path('cahier-texte/<int:cours_id>/ajouter/', views.ajouter_contenu, name='ajouter_contenu'),
]