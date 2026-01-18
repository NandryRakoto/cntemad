from django.contrib import admin
from .models import Publication, Comments

class CommentsInline(admin.TabularInline):
    """Affiche les commentaires en ligne dans la page de la publication"""
    model = Comments
    extra = 0
    readonly_fields = ('auteur', 'created', 'contenu')
    fields = ('auteur', 'contenu', 'created')
    can_delete = True

class PublicationAdmin(admin.ModelAdmin):
    """Personnalisation de l'admin pour les Publications"""
    model = Publication
    
    # Affichage dans la liste
    list_display = ('id', 'auteur', 'get_contenu_preview', 'get_comments_count', 'date_publication', 'get_likes_count')
    list_filter = ('date_publication', 'auteur')
    search_fields = ('auteur__username', 'contenu')
    ordering = ('-date_publication',)
    readonly_fields = ('date_publication', 'liked', 'get_image_preview')
    
    # Champs dans le formulaire
    fieldsets = (
        ('Auteur', {'fields': ('auteur',)}),
        ('Contenu', {'fields': ('contenu', 'image', 'get_image_preview')}),
        ('Interactions', {'fields': ('liked',), 'classes': ('collapse',)}),
        ('Dates', {'fields': ('date_publication',)}),
    )
    
    # Inliner pour les commentaires
    inlines = [CommentsInline]
    
    def get_contenu_preview(self, obj):
        """Affiche un aperçu du contenu"""
        preview = obj.contenu[:50] + '...' if len(obj.contenu) > 50 else obj.contenu
        return preview
    get_contenu_preview.short_description = 'Contenu'
    
    def get_comments_count(self, obj):
        """Affiche le nombre de commentaires"""
        count = obj.comments.count()
        return f"{count} commentaire(s)"
    get_comments_count.short_description = 'Commentaires'
    
    def get_likes_count(self, obj):
        """Affiche le nombre de likes"""
        count = obj.liked.count()
        return f"{count} like(s)"
    get_likes_count.short_description = 'Likes'
    
    def get_image_preview(self, obj):
        """Affiche un aperçu de l'image"""
        if obj.image:
            return f'<img src="{obj.image.url}" width="200" height="auto" />'
        return 'Pas d\'image'
    get_image_preview.allow_tags = True
    get_image_preview.short_description = 'Aperçu de l\'image'

class CommentsAdmin(admin.ModelAdmin):
    """Personnalisation de l'admin pour les Commentaires"""
    model = Comments
    
    # Affichage dans la liste
    list_display = ('id', 'auteur', 'publication', 'get_contenu_preview', 'created')
    list_filter = ('created', 'auteur', 'publication__auteur')
    search_fields = ('auteur__username', 'contenu', 'publication__auteur__username')
    ordering = ('-created',)
    readonly_fields = ('created', 'publication', 'auteur')
    
    # Champs dans le formulaire
    fieldsets = (
        ('Publication', {'fields': ('publication',)}),
        ('Auteur', {'fields': ('auteur',)}),
        ('Contenu', {'fields': ('contenu',)}),
        ('Dates', {'fields': ('created',)}),
    )
    
    def get_contenu_preview(self, obj):
        """Affiche un aperçu du contenu du commentaire"""
        preview = obj.contenu[:50] + '...' if len(obj.contenu) > 50 else obj.contenu
        return preview
    get_contenu_preview.short_description = 'Contenu'

admin.site.register(Publication, PublicationAdmin)
admin.site.register(Comments, CommentsAdmin)
