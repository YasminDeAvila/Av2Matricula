from django import forms

from portal.models import Professor  # ERRO: importação relativa falha no django.
# Correção: add importação a partir da raiz do projeto 

class ProfessorForm(forms.ModelForm):
    class Meta:  # A classe meta serve para configurar o form
        model = Professor  # Define o model que o form representa
        fields = ['nome', 'sobrenome', 'email', 'telefone', 'registro',]
