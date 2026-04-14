from django.urls import path
from .views import ArticleListView, ArticleDetailView 

from .views import (

    ArticleListView,
    ArticleDeleteView,
    ArticleCreateView,
    ArticleUpdateView,
    ArticleDetailView
)


urlpatterns = [
    path('', ArticleListView.as_view(), name='home'),
    path('article/<slug:slug>/', ArticleDetailView.as_view(), name='detail'),

    path('create/', ArticleCreateView.as_view(), name='create'),
    path('article/<slug:slug>/edit/', ArticleUpdateView.as_view(), name='update'),
    path('article/<slug:slug>/delete/', ArticleDeleteView.as_view(), name='delete'),
    
]