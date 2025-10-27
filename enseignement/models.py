from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Enseignant(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    matricule = models.CharField(max_length=20, unique=True)
    specialite = models.CharField(max_length=100)
    telephone = models.CharField(max_length=15)
    date_embauche = models.DateField()

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"

class Etudiant(models.Model):
    STATUT_CHOICES = [
        ('actif', 'Actif'),
        ('inactif', 'Inactif'),
        ('suspendu', 'Suspendu'),
    ]

    matricule = models.CharField(max_length=20, unique=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField()
    telephone = models.CharField(max_length=15)
    date_naissance = models.DateField()
    statut = models.CharField(max_length=10, choices=STATUT_CHOICES, default='actif')
    date_inscription = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.prenom} {self.nom} - {self.matricule}"

class Cours(models.Model):
    code = models.CharField(max_length=20, unique=True)
    intitule = models.CharField(max_length=200)
    description = models.TextField()
    enseignant = models.ForeignKey(Enseignant, on_delete=models.CASCADE)
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.code} - {self.intitule}"

class Inscription(models.Model):
    etudiant = models.ForeignKey(Etudiant, on_delete=models.CASCADE)
    cours = models.ForeignKey(Cours, on_delete=models.CASCADE)
    date_inscription = models.DateField(auto_now_add=True)
    est_actif = models.BooleanField(default=True)

    class Meta:
        unique_together = ['etudiant', 'cours']

class Seance(models.Model):
    cours = models.ForeignKey(Cours, on_delete=models.CASCADE)
    date_seance = models.DateTimeField()
    duree = models.IntegerField(help_text="Durée en minutes")
    objectif = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.cours.code} - {self.date_seance.strftime('%d/%m/%Y %H:%M')}"

class Presence(models.Model):
    seance = models.ForeignKey(Seance, on_delete=models.CASCADE)
    etudiant = models.ForeignKey(Etudiant, on_delete=models.CASCADE)
    present = models.BooleanField(default=False)
    date_appel = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['seance', 'etudiant']

class CahierTexte(models.Model):
    cours = models.ForeignKey(Cours, on_delete=models.CASCADE)
    titre = models.CharField(max_length=200)
    contenu = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.cours.code} - {self.titre}"