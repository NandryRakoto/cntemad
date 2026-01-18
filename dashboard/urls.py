from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_home, name='dashboard'),
    path('add_publication/', views.add_pub, name='add_pub'),
    path('like_publication/', views.like_publication ,name='like_publication'),
    path('add_comment/', views.add_comment , name="add_comment"),
    path('publication_detail/<int:id>/' , views.publication_detail , name="publication_detail"),
    path('delete_publication/<int:id>/', views.delete_publication, name='delete_publication'),
    path('edit_publication/<int:id>/', views.edit_publication, name='edit_publication'),
    path('delete_comment/<int:id>/', views.delete_comment, name='delete_comment'),
    path('edit_comment/<int:id>/', views.edit_comment, name='edit_comment'),
]