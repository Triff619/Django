from django.urls import path
from . import views

urlpatterns = [
    path('article/<int:article_pk>/comment/', views.create_comment, name='create-comment'),

]