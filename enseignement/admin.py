from django.contrib import admin
from .models import *

@admin.register(Enseignant)
class EnseignantAdmin(admin.ModelAdmin):
    list_display = ('user', 'matricule', 'specialite', 'telephone')
    search_fields = ('user__first_name', 'user__last_name', 'matricule')

@admin.register(Etudiant)
class EtudiantAdmin(admin.ModelAdmin):
    list_display = ('matricule', 'nom', 'prenom', 'email', 'statut')
    list_filter = ('statut',)
    search_fields = ('nom', 'prenom', 'matricule')

@admin.register(Cours)
class CoursAdmin(admin.ModelAdmin):
    list_display = ('code', 'intitule', 'enseignant', 'date_creation')
    list_filter = ('enseignant',)
    search_fields = ('code', 'intitule')

@admin.register(Inscription)
class InscriptionAdmin(admin.ModelAdmin):
    list_display = ('etudiant', 'cours', 'date_inscription', 'est_actif')
    list_filter = ('est_actif', 'cours')

@admin.register(Seance)
class SeanceAdmin(admin.ModelAdmin):
    list_display = ('cours', 'date_seance', 'duree')
    list_filter = ('cours',)

@admin.register(Presence)
class PresenceAdmin(admin.ModelAdmin):
    list_display = ('etudiant', 'seance', 'present', 'date_appel')
    list_filter = ('present', 'seance__cours')

@admin.register(CahierTexte)
class CahierTexteAdmin(admin.ModelAdmin):
    list_display = ('cours', 'titre', 'date_creation')
    list_filter = ('cours',)