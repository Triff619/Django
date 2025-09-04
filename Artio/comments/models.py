from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class Comment(models.Model):
    content = models.TextField(null=False, blank=False)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    article = models.ForeignKey('articles.Article', on_delete=models.CASCADE, related_name='comments')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'Comment {self.id} by {self.author.username}'
    
    def get_absolute_url(self):
        return reverse('article-detail', kwargs={'pk': self.article.pk})
    
    class Meta:
        app_label = 'comments'