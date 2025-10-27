from django import forms
from .models import *

class EtudiantForm(forms.ModelForm):
    class Meta:
        model = Etudiant
        fields = '__all__'
        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date'}),
        }

class CoursForm(forms.ModelForm):
    class Meta:
        model = Cours
        fields = ['code', 'intitule', 'description']

class SeanceForm(forms.ModelForm):
    class Meta:
        model = Seance
        fields = ['date_seance', 'duree', 'objectif']
        widgets = {
            'date_seance': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

class CahierTexteForm(forms.ModelForm):
    class Meta:
        model = CahierTexte
        fields = ['titre', 'contenu']

class PresenceForm(forms.Form):
    def __init__(self, *args, **kwargs):
        etudiants = kwargs.pop('etudiants')
        super().__init__(*args, **kwargs)
        for etudiant in etudiants:
            self.fields[f'etudiant_{etudiant.id}'] = forms.BooleanField(
                required=False,
                label=f"{etudiant.prenom} {etudiant.nom}",
                initial=True
            )