from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import ArticleCreationForm
from .models import Article
from django.core.paginator import Paginator
from django.db import models


@login_required
def create_article(request):
    if request.method == 'POST':
        form = ArticleCreationForm(request.POST)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            messages.success(request,'Article created successfully!')
            return redirect('article-list')
    else:
        form = ArticleCreationForm()
    return render(request,'articles/create_article.html',{'form':form})


@login_required
def update_article(request, pk):
    article = get_object_or_404(Article,pk = pk, author = request.user)

    if request.method == 'POST':
        form = ArticleCreationForm(request.POST, instance = article)
        if form.is_valid():
            form.save()
            messages.success(request,'Article updated successfully!')
            return redirect(article.get_absolute_url())
    else:
        form = ArticleCreationForm(instance = article)
    
    return render(request,'articles/update_article.html',{
        'form':form,
        'article': article})

@login_required
def article_list(request):
    # Получаем все статьи, отсортированные по дате создания (новые сначала)
    articles_list = Article.objects.all().order_by('-created_at')
    
    # Поиск
    search_query = request.GET.get('q')
    if search_query:
        articles_list = articles_list.filter(
            models.Q(title__icontains=search_query) |
            models.Q(content__icontains=search_query)
        )
    
    # Пагинация
    paginator = Paginator(articles_list, 9)  # 9 статей на страницу
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'articles': page_obj,
        'page_obj': page_obj,
        'is_paginated': paginator.num_pages > 1,
    }
    
    return render(request, 'articles/articles.html', context)

@login_required
def article_detail(request,pk):
    article = get_object_or_404(Article,pk=pk)
    return render(request,'articles/article_detail.html',{'article': article})

@login_required
def delete_article(request,pk):
    article = get_object_or_404(Article,pk = pk, author = request.user)
    if request.method == 'POST':
        article_title = article.title
        article.delete()
        messages.success(request,f'Article: "{article_title}" has been deleted!')
        return redirect('article-list')

    return render(article_detail)