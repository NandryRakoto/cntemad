
from django.shortcuts import render, redirect
from .models import CustomUser
from .forms import RegisterForm, LoginForm
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.tokens import default_token_generator
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.core.mail import send_mail
from django.conf import settings
from dashboard.models import Publication


def register(request):
    
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = RegisterForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Inscription réussie. Vous pouvez maintenant vous connecter.")
            return redirect('login')
        else:
            messages.error(request, "Erreur lors de l'inscription. Veuillez vérifier les informations fournies.")
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    form = LoginForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            try:
                user_obj = CustomUser.objects.get(email=email)
                user = authenticate(request, username=user_obj.username, password=password)
                if user is not None:
                    login(request, user)
                    messages.success(request, 'Connexion réussie.')
                    return redirect('dashboard')
                else:
                    messages.error(request, "Nom d'utilisateur ou mot de passe incorrect.")
            except CustomUser.DoesNotExist:
                messages.error(request, "Nom d'utilisateur ou mot de passe incorrect.")
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    from django.contrib.auth import logout
    logout(request)
    messages.success(request, "Vous avez été déconnecté avec succès.")
    return redirect('login')

def password_reset(request):
    """Affiche le formulaire de réinitialisation du mot de passe"""
    if request.method == 'POST':
        email = request.POST.get('email')
        try:
            user = CustomUser.objects.get(email=email)
            # Générer un token
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            token = default_token_generator.make_token(user)
            
            # Construire l'URL de réinitialisation
            reset_url = f"{request.build_absolute_uri('/accounts/password-reset-confirm/')}{uid}/{token}/"
            
            # Envoyer l'email
            send_mail(
                'Réinitialisation de votre mot de passe - Cntemad-Hub',
                f"""Bonjour {user.first_name or user.username},

Vous avez demandé une réinitialisation de votre mot de passe.
Cliquez sur le lien ci-dessous pour le réinitialiser:

{reset_url}

Ce lien expirera dans 24 heures.

Si vous n'avez pas demandé cette réinitialisation, ignorez cet email.

Cordialement,
L'équipe Cntemad-Hub""",
                'noreply@cntemad-hub.com',
                [email],
                fail_silently=False,
            )
            messages.success(request, 'Un email de réinitialisation a été envoyé à votre adresse email.')
            return redirect('login')
        except CustomUser.DoesNotExist:
            # Pour des raisons de sécurité, ne pas révéler si l'email existe
            messages.info(request, 'Si cet email existe dans notre système, un email de réinitialisation a été envoyé.')
            return redirect('login')
    
    return render(request, 'accounts/password_reset.html')


def password_reset_confirm(request, uidb64, token):
    """Affiche le formulaire pour confirmer la réinitialisation du mot de passe"""
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = CustomUser.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, CustomUser.DoesNotExist):
        user = None
    
    if user is not None and default_token_generator.check_token(user, token):
        if request.method == 'POST':
            password = request.POST.get('password1')
            password_confirm = request.POST.get('password2')
            
            if password and password_confirm:
                if password == password_confirm:
                    if len(password) < 8:
                        messages.error(request, 'Le mot de passe doit contenir au moins 8 caractères.')
                    else:
                        user.set_password(password)
                        user.save()
                        messages.success(request, 'Votre mot de passe a été réinitialisé avec succès. Vous pouvez maintenant vous connecter.')
                        return redirect('login')
                else:
                    messages.error(request, 'Les mots de passe ne correspondent pas.')
            else:
                messages.error(request, 'Veuillez remplir tous les champs.')
        
        return render(request, 'accounts/password_reset_confirm.html')
    else:
        messages.error(request, 'Le lien de réinitialisation est invalide ou a expiré.')
        return redirect('login')

@login_required
def profile_view(request, username=None):
    """Affiche le profil d'un utilisateur"""
    if username:
        user = CustomUser.objects.get(username=username)
    else:
        user = request.user
    
    publications = Publication.objects.filter(auteur=user).order_by('-date_publication')
    context = {
        'profile_user': user,
        'publications': publications,
        'is_own_profile': user == request.user
    }
    return render(request, 'accounts/profile.html', context)

@login_required
def update_profile(request):
    user = request.user
    if request.method == 'POST':
        user.username = request.POST.get('username')
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.email = request.POST.get('email')
        user.niveau = request.POST.get('niveau')
        if 'photo' in request.FILES:
            user.photo = request.FILES['photo']
        user.filiere = request.POST.get('filiere')
        user.save()
        messages.success(request, "Profil mis à jour avec succès.")
        return redirect('profile')
    return render(request, 'accounts/update_profile.html')
