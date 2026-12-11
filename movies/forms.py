# movies/forms.py
from django import forms
from .models import Review, Movie, MemoryNote

class MemoryNoteForm(forms.ModelForm):
    class Meta:
        model = MemoryNote
        fields = ['note_title', 'note_body', 'unlock_on']
        widgets = {
            'unlock_on': forms.DateInput(attrs={'type': 'date'}),
        }

class SearchForm(forms.Form):
    query = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search for movies...'
        })
    )

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['user', 'content', 'rating']
        widgets = {
            'user': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Name'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write your review here...',
                'rows': 4
            }),
            'rating': forms.Select(attrs={
                'class': 'form-control'
            }, choices=[(i, f"{i} Stars") for i in range(1, 6)])
        }