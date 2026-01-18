from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

# Personnalisation de l'admin pour CustomUser
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    
    # Affichage dans la liste
    list_display = ('username', 'email', 'first_name', 'last_name', 'filiere', 'niveau', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active', 'filiere', 'niveau')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('-date_joined',)
    
    # Champs dans le formulaire d'édition
    fieldsets = (
        ('Informations de connexion', {'fields': ('username', 'password')}),
        ('Informations personnelles', {'fields': ('first_name', 'last_name', 'email', 'photo')}),
        ('Informations académiques', {'fields': ('filiere', 'niveau')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Dates importantes', {'fields': ('last_login', 'date_joined')}),
    )
    
    # Champs au formulaire d'ajout
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'filiere', 'niveau'),
        }),
    )

admin.site.register(CustomUser, CustomUserAdmin)
