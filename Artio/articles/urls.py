from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_article, name='article-create'),
    path('<int:pk>/edit/', views.update_article, name='article-update'),
    path('', views.article_list, name='article-list'),
    path('<int:pk>/', views.article_detail, name='article-detail'),
    path('<int:pk>/delete/', views.delete_article, name='article-delete'),
    path('<int:pk>/edit/', views.update_article, name='article-update'),
]