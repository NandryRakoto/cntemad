# Administration Django Revision

## Accès à l'Administration

L'interface d'administration est accessible à l'URL: `http://localhost:8000/admin/`

### Identifiants de connexion
- **Nom d'utilisateur**: Le superuser créé
- **Mot de passe**: Le mot de passe défini lors de la création

## Modules disponibles dans l'Admin

### 1. **Authentification et Autorisation** (Django)
   - Utilisateurs
   - Groupes
   - Permissions

### 2. **Gestion des Utilisateurs (Accounts)**
   - **Utilisateurs (CustomUser)**
     - Affichage: nom d'utilisateur, email, filière, niveau
     - Recherche par: nom d'utilisateur, email
     - Filtres par: statut, filière, niveau
     - Édition complète des informations utilisateur
     - Gestion des permissions

### 3. **Gestion du Contenu (Dashboard)**

#### **Publications**
   - Liste avec aperçu du contenu
   - Affichage du nombre de commentaires et likes
   - Filtres par: date, auteur
   - Recherche par: auteur, contenu
   - Affichage de l'image en aperçu
   - Gestion des commentaires depuis la fiche publication (inline)
   - Actions disponibles:
     - Ajouter une publication
     - Modifier une publication
     - Supprimer une publication
     - Voir les commentaires associés

#### **Commentaires**
   - Liste avec aperçu du contenu
   - Affichage: auteur, publication, date
   - Filtres par: date, auteur, publication de l'auteur
   - Recherche par: auteur, contenu, auteur de la publication
   - Actions disponibles:
     - Ajouter un commentaire
     - Modifier un commentaire
     - Supprimer un commentaire

## Fonctionnalités de l'Interface

### Barre de Navigation
- Lien vers l'accueil
- Affichage de l'utilisateur connecté
- Bouton de déconnexion

### Recherche
- Recherche rapide pour les publications et commentaires
- Filtres multi-critères

### Filtrage
- Filtrer par date, auteur, statut, etc.
- Filtres disponibles dans la barre latérale droite

### Affichage des Données
- Pagination automatique
- Tri par colonne
- Aperçu des images
- Affichage des statistiques (commentaires, likes)

## Design Personnalisé

L'interface admin bénéficie d'un design moderne:
- **Couleur principale**: Vert (thème Revision)
- **Layout responsive**: S'adapte aux différentes tailles d'écran
- **Typographie**: Inter / Poppins
- **Animations**: Transitions fluides
- **Accessibilité**: Contraste élevé, navigation au clavier

## Actions à partir de l'Admin

### Gestion des Utilisateurs
1. Ajouter un nouvel utilisateur
2. Modifier les informations d'un utilisateur
3. Réinitialiser le mot de passe
4. Gérer les permissions
5. Désactiver/Activer un compte

### Gestion des Publications
1. Publier manuellement une publication
2. Modifier le contenu
3. Changer l'image
4. Gérer les likes
5. Voir et gérer les commentaires

### Gestion des Commentaires
1. Ajouter un commentaire
2. Modifier le texte d'un commentaire
3. Supprimer un commentaire inapproprié
4. Voir la publication associée

## Conseils d'Utilisation

- **Sauvegarde**: Tous les changements sont automatiquement sauvegardés
- **Suppression**: Une confirmation est demandée avant toute suppression
- **Recherche**: Utilisez les champs de recherche pour trouver rapidement
- **Filtres**: Combinez plusieurs filtres pour affiner votre recherche
- **Responsive**: L'admin fonctionne bien sur les appareils mobiles

## Notes de Sécurité

- ⚠️ N'oublie pas de te déconnecter quand tu finis
- ⚠️ Les actions de suppression sont irréversibles
- ⚠️ Ne partage jamais tes identifiants admin
- ⚠️ Utilise un mot de passe fort
