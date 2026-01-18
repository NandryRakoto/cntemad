from django.shortcuts import render, redirect , get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Publication,Comments
from .forms import PublicationForm
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods

@login_required
def dashboard_home(request):
    publication = Publication.objects.all().order_by('-date_publication')
    return render(request, 'dashboard/dashboard.html' ,{'pub' : publication})
# Create your views here.

@login_required
def add_pub(request):
    if request.method == 'POST':
        form = PublicationForm(request.POST, request.FILES)
        if form.is_valid():
            publication = form.save(commit=False)
            publication.auteur = request.user
            publication.save()
            return redirect('dashboard')
        else:
            return render(request,'dashboard/add_pub.html',{'form': form, 'message': 'Erreur lors de la création de la publication.'})
    else:
        form = PublicationForm()
    return render(request,'dashboard/add_pub.html',{'form': form})

def like_publication(request):
    publication_id = request.POST.get('publication')
    publication = get_object_or_404(Publication , id=publication_id)
    utilisateur = request.user
    
    if utilisateur in publication.liked.all():
         publication.liked.remove(utilisateur)
         isLiked=True
    else:
        publication.liked.add(utilisateur)
        isLiked=False
        
    return JsonResponse({
        'isLiked' : isLiked,
        'count' : publication.liked.count()
    })
    
def add_comment(request):
    if request.method == 'POST':
        publication_id = request.POST.get('publication_id')
        contenu = request.POST.get('contenu')
        
        if not contenu.strip():
            return JsonResponse(
                {
                    "error" : "Commentaire vide"
                },
                status=400
            )
            
        publication = get_object_or_404( Publication  ,id=publication_id)
        Comments.objects.create( 
            publication=publication,
            contenu=contenu,
            auteur=request.user
        )
        
        return JsonResponse({
            'contenu' : contenu,
            'auteur' : request.user.username,
            'count' : publication.comments.count(),
            'created' : "À l'instant"
        })
    
    return JsonResponse({
        'error' : 'Erreur'
    }, status=405)
    
def publication_detail(request , id):
    publication = get_object_or_404(Publication , id=id)
    return render(request,"dashboard/detail.html",{'pub' : publication})

@login_required
@require_http_methods(["DELETE"])
def delete_publication(request, id):
    publication = get_object_or_404(Publication, id=id)
    
    # Vérifier que l'utilisateur est le propriétaire
    if publication.auteur != request.user:
        return JsonResponse({
            'error': 'Vous ne pouvez pas supprimer cette publication'
        }, status=403)
    
    publication.delete()
    return JsonResponse({
        'success': 'Publication supprimée'
    })

@login_required
@require_http_methods(["POST"])
def edit_publication(request, id):
    publication = get_object_or_404(Publication, id=id)
    
    # Vérifier que l'utilisateur est le propriétaire
    if publication.auteur != request.user:
        return JsonResponse({
            'error': 'Vous ne pouvez pas modifier cette publication'
        }, status=403)
    
    contenu = request.POST.get('contenu', '').strip()
    
    if not contenu:
        return JsonResponse({
            'error': 'Le contenu ne peut pas être vide'
        }, status=400)
    
    publication.contenu = contenu
    
    # Gérer l'image si elle est fournie
    if 'image' in request.FILES:
        publication.image = request.FILES['image']
    
    publication.save()
    
    return JsonResponse({
        'success': 'Publication modifiée',
        'contenu': publication.contenu
    })

@login_required
@require_http_methods(["DELETE"])
def delete_comment(request, id):
    comment = get_object_or_404(Comments, id=id)
    
    # Vérifier que l'utilisateur est le propriétaire
    if comment.auteur != request.user:
        return JsonResponse({
            'error': 'Vous ne pouvez pas supprimer ce commentaire'
        }, status=403)
    
    publication_id = comment.publication.id
    comment.delete()
    
    return JsonResponse({
        'success': 'Commentaire supprimé',
        'publication_id': publication_id
    })

@login_required
@require_http_methods(["POST"])
def edit_comment(request, id):
    comment = get_object_or_404(Comments, id=id)
    
    # Vérifier que l'utilisateur est le propriétaire
    if comment.auteur != request.user:
        return JsonResponse({
            'error': 'Vous ne pouvez pas modifier ce commentaire'
        }, status=403)
    
    contenu = request.POST.get('contenu', '').strip()
    
    if not contenu:
        return JsonResponse({
            'error': 'Le contenu ne peut pas être vide'
        }, status=400)
    
    if len(contenu) > 150:
        return JsonResponse({
            'error': 'Le commentaire ne peut pas dépasser 150 caractères'
        }, status=400)
    
    comment.contenu = contenu
    comment.save()
    
    return JsonResponse({
        'success': 'Commentaire modifié',
        'contenu': comment.contenu
    })