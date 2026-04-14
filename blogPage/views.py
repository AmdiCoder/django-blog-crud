from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Article
from django.contrib.auth.mixins import LoginRequiredMixin
# LISTE
class ArticleListView(ListView):
    model = Article
    template_name = 'blogPage/home.html'
    context_object_name = 'articles'

# DETAIL
class ArticleDetailView(DetailView):
    model = Article
    template_name = 'blogPage/detail.html'
    context_object_name = 'article'

# CREATE
class ArticleCreateView(LoginRequiredMixin, CreateView):
    model = Article
    fields = ['titre', 'contenu', 'image', 'slug']
    template_name = 'blogPage/create.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        form.instance.auteur = self.request.user
        return super().form_valid(form)


# UPDATE
class ArticleUpdateView(UpdateView):
    model = Article
    fields = ['titre', 'contenu', 'image', 'slug']
    template_name = 'blogPage/update.html'
    success_url = reverse_lazy('home')

# DELETE
class ArticleDeleteView(DeleteView):
    model = Article
    template_name = 'blogPage/delete.html'
    success_url = reverse_lazy('home')