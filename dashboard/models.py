from django.db import models
from accounts.models import CustomUser

# Create your models here.
class Publication(models.Model):
    auteur = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    contenu = models.TextField(blank=True , null=True)
    image = models.ImageField(upload_to='publication_images/', blank=True, null=True)
    date_publication = models.DateTimeField(auto_now_add=True)
    liked = models.ManyToManyField(CustomUser, related_name='liked', blank=True)
    
    def __str__(self):
        return f"Publication de {self.auteur.username} le {self.date_publication.strftime('%Y-%m-%d %H:%M')}"

class Comments(models.Model):
    publication = models.ForeignKey(Publication , on_delete=models.CASCADE, related_name="comments")
    auteur = models.ForeignKey(CustomUser , on_delete=models.CASCADE)
    contenu = models.CharField(max_length=150)
    created = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Commentaire de {self.auteur.username}"