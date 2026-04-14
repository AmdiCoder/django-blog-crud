from django.contrib import admin
from .models import Article

# Register your models here.
@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('titre', 'auteur', 'date_publication', 'published')
    list_filter = ('published', 'date_publication')
    search_fields = ('titre', 'contenu')