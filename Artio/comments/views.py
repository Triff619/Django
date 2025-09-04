from django.shortcuts import get_object_or_404, redirect, render
from articles.models import Article
from .forms import CommentForm
from django.contrib import messages



def create_comment(request,article_pk):
    article = get_object_or_404(Article,pk = article_pk)

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.article = article
            comment.author = request.user
            comment.save()
            messages.success(request,'Comment has been posted!')
            return redirect('article-detail',pk=article.pk)
    else:
        form = CommentForm()
    
    context = {
        'form':form,
        'article':article
    }
    return render(request,'comments/create_comment.html',context)


