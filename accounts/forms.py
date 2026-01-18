from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class RegisterForm(UserCreationForm):
    NIVEAU_CHOICES = [
        ('', '-- Sélectionner un niveau --'),
        ('L1', 'Licence 1'),
        ('L2', 'Licence 2'),
        ('L3', 'Licence 3'),
        ('M1', 'Master 1'),
        ('M2', 'Master 2'),
    ]

    FILIERE_CHOICES = [
        ('', '-- Sélectionner une filière --'),
        ('informatique', 'Informatique'),
        ('génie Industriel', 'Génie Industriel'),
        ('communication', 'Communication'),
        ('droit', 'Droit'),
        ('télé-communication','Télé-communication'),
        ('commerce','Commerce'),
    ]

    username = forms.CharField(max_length=150, required=True, help_text=None)
    password1 = forms.CharField(widget=forms.PasswordInput, required=True, help_text=None)
    password2 = forms.CharField(widget=forms.PasswordInput, required=True, help_text=None)
    email = forms.EmailField(required=True)
    niveau = forms.ChoiceField(choices=NIVEAU_CHOICES, required=False)
    filiere = forms.ChoiceField(choices=FILIERE_CHOICES, required=False)
    photo = forms.ImageField(required=False, widget=forms.ClearableFileInput)
    
    class Meta:
        model = CustomUser
        fields = ['username','first_name','last_name', 'email', 'niveau', 'photo', 'filiere', 'password1', 'password2']
        
    def email_clean(self):
            email = self.cleaned_data.get('email')
            if CustomUser.objects.filter(email=email).exists():
                raise forms.ValidationError("Cette email est déjà utilisée.")
            return email

class LoginForm(forms.Form):
    email = forms.EmailField(required=True)
    password = forms.CharField(widget=forms.PasswordInput, required=True)