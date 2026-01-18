# 💡 Tips & Astuces Admin Django

## Navigation Rapide

### Raccourcis Clavier
- `Ctrl + F` - Ouvrir la recherche
- `Ctrl + L` - Focus sur barre d'adresse
- `Tab` - Naviguer entre les champs

### URLs Directes
```
/admin/                           → Accueil
/admin/accounts/customuser/       → Liste des utilisateurs
/admin/dashboard/publication/     → Liste des publications
/admin/dashboard/comments/        → Liste des commentaires
/admin/accounts/customuser/1/     → Éditer utilisateur #1
```

## Recherche Avancée

### Astuce: Recherche par Auteur
Dans la barre de recherche Publications:
```
jean dupont    → Trouve les publications de Jean Dupont
```

### Filtrer par Date
Utilise le filtre "Date publication":
- Aujourd'hui
- Cette semaine
- Ce mois
- Cette année

### Combinaison de Filtres
Tu peux combiner plusieurs filtres simultanément:
1. Clique sur une date
2. Puis sur un auteur
3. Puis sur une filière
→ Les résultats se filtrent en cascade

## Gestion des Utilisateurs

### Créer un Nouvel Utilisateur
```
1. Accounts → Utilisateurs
2. + Ajouter utilisateur
3. Remplir: username, mot de passe (x2)
4. Enregistrer et continuer
5. Remplir: email, filière, niveau, photo
6. Enregistrer
```

### Réinitialiser un Mot de Passe
```
1. Cliquer sur l'utilisateur
2. Dans "Informations de connexion" → Changer le mot de passe
3. Utiliser la fonction de changement
```

### Donner les Droits Admin
```
1. Éditer l'utilisateur
2. Cocher "Superutilisateur" OU "Statut Staff"
3. Enregistrer
```

### Désactiver un Compte
```
1. Éditer l'utilisateur
2. Décocher "Actif"
3. Enregistrer
→ L'utilisateur ne pourra plus se connecter
```

## Gestion des Publications

### Ajouter une Publication Manuelle
```
1. Dashboard → Publications
2. + Ajouter publication
3. Sélectionner l'auteur
4. Écrire le contenu
5. Ajouter l'image (optionnel)
6. Enregistrer
```

### Supprimer une Publication
**Attention**: Cela supprimera aussi tous les commentaires!

```
1. Sélectionner la publication
2. En bas: sélectionner "Supprimer les éléments sélectionnés"
3. Confirmer
```

### Gérer les Likes
Tu peux voir qui a liké une publication:
```
1. Cliquer sur la publication
2. Section "Interactions" → déplier
3. Voir la liste des utilisateurs qui ont liké
```

## Gestion des Commentaires

### Supprimer un Commentaire Inapproprié
```
1. Dashboard → Commentaires
2. Cliquer sur le commentaire
3. En bas: cliquer "Supprimer"
4. Confirmer
```

### Modifier un Commentaire
```
1. Cliquer sur le commentaire
2. Éditer le texte
3. Enregistrer
```

### Voir la Publication Originale
Dans la fiche commentaire, clique sur "Publication" pour voir le post original.

## Astuces de Performance

### Charger Plus Rapidement
- Utilise les filtres d'abord
- Puis la recherche
- Cela réduit le nombre de résultats

### Exporter les Données
Sélectionne les publications/commentaires et exporte en CSV:
```
Sélectionner → Ajouter l'action "Exporter en CSV"
```

### Rechercher Efficacement
Au lieu de:
```
"jean" → 50 résultats
```

Utilise:
```
"jean@email.com" → 1 résultat
```

## Conseils de Modération

### Commenter Régulièrement
✅ Contrôle les nouveaux commentaires chaque jour
✅ Signale les commentaires inappropriés
✅ Encourage la participation

### Maintenir la Qualité
✅ Supprime les spams
✅ Modifie les commentaires avec fautes graves
✅ Récompense les bons contributeurs

### Gérer les Conflits
✅ Reste impartial
✅ Applique les règles de manière cohérente
✅ Communique poliment

## Bugues Courants & Solutions

### Le CSS n'apparaît pas?
**Solution**:
```bash
python manage.py collectstatic --noinput
# Puis redémarrer le serveur
python manage.py runserver
```

### Les images ne s'affichent pas?
**Vérifier**:
1. Le fichier existe dans `/media/publication_images/`
2. L'URL est correcte
3. Les permissions du dossier

### Les filtres ne fonctionnent pas?
**Solution**:
- Effacer le cache du navigateur
- Ou utiliser Ctrl+Shift+Suppr

### Trop lent pour charger?
**Optimisations**:
1. Réduis le nombre de résultats par page
2. Utilise les filtres d'abord
3. Limite la recherche à un champ spécifique

## Sécurité

### Protéger le Compte Admin
```
✅ Mot de passe fort (min 12 caractères)
✅ Pas le même que d'autres comptes
✅ Mélanger: majuscules, minuscules, chiffres, symboles
✅ Changer régulièrement (ex: tous les 3 mois)
```

### À Ne Pas Faire
```
❌ Donner l'URL admin à un utilisateur normal
❌ Partager le mot de passe
❌ Laisser l'admin ouvert sans surveillance
❌ Supprimer sans réfléchir
```

## Automatisation Personnelle

### Script Python pour Actions Récurrentes
```python
# Exemple: supprimer les commentaires vieux de 1 an
from dashboard.models import Comments
from datetime import timedelta
from django.utils import timezone

cutoff_date = timezone.now() - timedelta(days=365)
Comments.objects.filter(created__lt=cutoff_date).delete()
```

### Tâches Programmées
Utilise `celery` ou `django-cron` pour:
- Nettoyer les données anciennes
- Envoyer des rapports
- Archiver les publications

## Rapports Utiles

### Nombre d'Utilisateurs Actifs
```
Accounts → Utilisateurs → Filtrer par "Actif"
```

### Nombre de Publications Ce Mois
```
Dashboard → Publications → Filtrer par "Ce mois"
```

### Utilisateurs les Plus Actifs
```
Tri par: Ajouter custom query pour compter les publications/commentaires
```

## Maintenance Régulière

### Quotidienne
- ✅ Vérifier les nouveaux commentaires
- ✅ Modérer si nécessaire

### Hebdomadaire
- ✅ Vérifier les rapports d'erreurs
- ✅ Nettoyer les données inutiles

### Mensuelle
- ✅ Sauvegarder la base de données
- ✅ Faire un rapport d'activité
- ✅ Planifier les optimisations

### Annuellement
- ✅ Archiver les anciennes données
- ✅ Faire une sécurité audit
- ✅ Mettre à jour Django si nécessaire

---

**Maîtrises l'admin comme un pro!** 🎯
