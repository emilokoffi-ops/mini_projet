from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import date
from .models import *
from .forms import *

def accueil(request):
    # Vérifier si l'utilisateur est connecté
    if not request.user.is_authenticated:
        # Si l'utilisateur n'est pas connecté, afficher une page d'accueil publique
        return render(request, 'enseignement/accueil_public.html')
    
    try:
        # Essayer de récupérer l'enseignant associé à l'utilisateur connecté
        enseignant = Enseignant.objects.get(user=request.user)
        cours_count = Cours.objects.filter(enseignant=enseignant).count()
        
        # Compter les étudiants inscrits aux cours de cet enseignant
        etudiants_count = Etudiant.objects.filter(
            inscription__cours__enseignant=enseignant,
            inscription__est_actif=True
        ).distinct().count()
        
        # Compter les appels d'aujourd'hui pour cet enseignant
        aujourd_hui = date.today()
        appels_count = Presence.objects.filter(
            seance__cours__enseignant=enseignant,
            date_appel__date=aujourd_hui
        ).values('seance').distinct().count()
        
        context = {
            'enseignant': enseignant,
            'cours_count': cours_count,
            'etudiants_count': etudiants_count,
            'appels_count': appels_count,
        }
    except Enseignant.DoesNotExist:
        # Si l'utilisateur n'est pas un enseignant, afficher des stats vides
        context = {
            'cours_count': 0,
            'etudiants_count': 0,
            'appels_count': 0,
        }
    
    return render(request, 'enseignement/accueil.html', context)

@login_required
def liste_cours(request):
    try:
        enseignant = Enseignant.objects.get(user=request.user)
        cours = Cours.objects.filter(enseignant=enseignant)
        return render(request, 'enseignement/liste_cours.html', {'cours': cours})
    except Enseignant.DoesNotExist:
        messages.error(request, "Vous n'êtes pas enregistré comme enseignant.")
        return redirect('accueil')

@login_required
def creer_cours(request):
    try:
        enseignant = Enseignant.objects.get(user=request.user)
    except Enseignant.DoesNotExist:
        messages.error(request, "Vous n'êtes pas enregistré comme enseignant.")
        return redirect('accueil')
    
    if request.method == 'POST':
        form = CoursForm(request.POST)
        if form.is_valid():
            cours = form.save(commit=False)
            cours.enseignant = enseignant
            cours.save()
            messages.success(request, 'Cours créé avec succès!')
            return redirect('liste_cours')
    else:
        form = CoursForm()
    
    return render(request, 'enseignement/creer_cours.html', {'form': form})

@login_required
def liste_etudiants(request):
    etudiants = Etudiant.objects.all()
    return render(request, 'enseignement/liste_etudiants.html', {'etudiants': etudiants})

@login_required
def ajouter_etudiant(request):
    if request.method == 'POST':
        form = EtudiantForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Étudiant ajouté avec succès!')
            return redirect('liste_etudiants')
    else:
        form = EtudiantForm()
    
    return render(request, 'enseignement/ajouter_etudiant.html', {'form': form})

@login_required
def appel(request, cours_id):
    cours = get_object_or_404(Cours, id=cours_id)
    etudiants = Etudiant.objects.filter(inscription__cours=cours, inscription__est_actif=True)
    
    if request.method == 'POST':
        form = PresenceForm(request.POST, etudiants=etudiants)
        if form.is_valid():
            # Créer une nouvelle séance
            seance = Seance.objects.create(
                cours=cours,
                date_seance=timezone.now(),
                duree=90,
                objectif="Appel de présence"
            )
            
            # Enregistrer les présences
            for etudiant in etudiants:
                present = form.cleaned_data.get(f'etudiant_{etudiant.id}', False)
                Presence.objects.create(
                    seance=seance,
                    etudiant=etudiant,
                    present=present
                )
            
            messages.success(request, 'Appel enregistré avec succès!')
            return redirect('liste_cours')
    else:
        form = PresenceForm(etudiants=etudiants)
    
    return render(request, 'enseignement/appel.html', {
        'cours': cours,
        'etudiants': etudiants,
        'form': form
    })

@login_required
def cahier_texte(request, cours_id):
    cours = get_object_or_404(Cours, id=cours_id)
    cahiers = CahierTexte.objects.filter(cours=cours)
    
    return render(request, 'enseignement/cahier_texte.html', {
        'cours': cours,
        'cahiers': cahiers
    })

@login_required
def ajouter_contenu(request, cours_id):
    cours = get_object_or_404(Cours, id=cours_id)
    
    if request.method == 'POST':
        form = CahierTexteForm(request.POST)
        if form.is_valid():
            cahier = form.save(commit=False)
            cahier.cours = cours
            cahier.save()
            messages.success(request, 'Contenu ajouté au cahier de texte!')
            return redirect('cahier_texte', cours_id=cours.id)
    else:
        form = CahierTexteForm()
    
    return render(request, 'enseignement/ajouter_contenu.html', {
        'form': form,
        'cours': cours
    })