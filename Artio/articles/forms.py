from django import forms
from .models import Article 

class ArticleCreationForm(forms.ModelForm):
    title = forms.CharField(
        required=True,
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter article title'
        })
    )
    content = forms.CharField(
        required=True,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Write your article content here...',
            'rows': 10
        })
    )

    class Meta:
        model = Article
        fields = ('title', 'content')