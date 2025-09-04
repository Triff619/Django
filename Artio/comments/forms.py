# comments/forms.py
from django import forms
from .models import Comment

class CommentForm(forms.ModelForm):
    content = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Write your comment here...',
            'rows': 4
        }),
        label='Comment',
        required=True
    )

    class Meta:
        model = Comment
        fields = ('content',)
