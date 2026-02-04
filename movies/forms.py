from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['content', 'rating']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control bg-dark text-white border-secondary',
                'rows': 3,
                'placeholder': 'Viết cảm nghĩ của bạn...'
            }),
            'rating': forms.NumberInput(attrs={
                'class': 'form-control bg-dark text-white border-secondary',
                'min': 1, 'max': 10
            })
        }