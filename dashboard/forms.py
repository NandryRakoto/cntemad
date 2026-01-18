from django import forms
from .models import Publication

class PublicationForm(forms.ModelForm):
    contenu = forms.CharField(widget=forms.Textarea, required=False)
    image = forms.ImageField(required=False)    
    class Meta:
        model = Publication
        fields = ['contenu', 'image']