from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.core.validators import FileExtensionValidator

class Genre(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name
class Director(models.Model):
    fullname = models.CharField(max_length=100,blank=True, null = True)
    bio = models.TextField(blank=True, null = True)
    def __str__(self):
        return self.fullname
class Movie(models.Model):
    user = models.ForeignKey(get_user_model(),on_delete=models.CASCADE)
    name = models.CharField(max_length=100 ,blank=True ,null = True)
    director =models.ForeignKey(Director,max_length=100,blank=True ,null = True,on_delete=models.SET_NULL)
    stars = models.TextField(blank=True ,null = True)
    imdb_rating = models.FloatField(blank=True ,null = True,default=0 ,validators=[
        MinValueValidator(0),
        MaxValueValidator(10)
    ])
    summary=models.TextField(blank=True, null = True)
    vote_percantage = models.PositiveIntegerField(blank=True ,null = True)
    total_voters = models.PositiveIntegerField(blank=True ,null = True)
    genre = models.ManyToManyField(Genre,blank=True ,null = True)
    created_at = models.DateTimeField(auto_now_add=True,blank=True ,null = True)
    budget = models.PositiveIntegerField(blank=True ,null = True)
    image = models.ImageField(upload_to='images/',default='images/static/default_image.jpg' ,null = True,blank=True)
    poster = models.ImageField(upload_to='posters/',null = True,blank=True)
    trailer = models.FileField(upload_to='trailers/',null=True,blank=True,validators=[FileExtensionValidator(allowed_extensions=['mp4', 'mov', 'avi'])])
    time_length = models.PositiveIntegerField(blank=True ,null = True)
    country = models.CharField(max_length=50,blank=True ,null = True)
    pg = models.CharField(max_length=10,blank=True ,null = True)
    downloadlink = models.URLField(blank=True ,null = True)
    quality = models.CharField(blank=True ,null = True)





    def __str__(self):
        return self.name

class Review(models.Model):
    movie = models.ForeignKey(Movie,on_delete=models.CASCADE,related_name='reviews')
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='user_reviews')
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True,blank=True ,null = True)
    # show = models.BooleanField(default=False)
    rating = models.PositiveIntegerField(blank=True ,null = True,validators=[
        MinValueValidator(0),
        MaxValueValidator(5)

    ])
    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['movie','user'],name='unique_review')
        ]



