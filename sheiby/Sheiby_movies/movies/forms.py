
from django.forms import ModelForm
from .models import Movie,Review
from django import forms

class MovieForm (ModelForm):
    class Meta:
        model = Movie
        fields = [
            'name','director','stars','imdb_rating', 'summary', 'vote_percantage', 'total_voters', 'genre', 'budget', 'image', 'poster',
            'trailer','time_length','country','pg','downloadlink','quality'
        ]

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['text', 'rating']
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Wrrrite your rewiew here...'
            }),
            'rating': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0,
                'max': 5,
                'step': 1
            })
        }