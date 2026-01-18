from django.contrib import admin
from django.apps import AppConfig


class RevisionAdminConfig(admin.AdminSite):
    site_header = "Administration Revision"
    site_title = "Revision Admin"
    index_title = "Bienvenue à l'Administration Revision"
    
    # Personnalisation de la page d'accueil
    def index(self, request, extra_context=None):
        extra_context = extra_context or {}
        extra_context['app_list'] = self.get_app_list(request)
        return super().index(request, extra_context=extra_context)
