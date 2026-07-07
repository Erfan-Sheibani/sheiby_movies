from django.contrib import admin

# Register your models here.
from .models import Movie,Genre,Director,Review
admin.site.register(Genre)
admin.site.register(Movie)
admin.site.register(Director)
admin.site.register(Review)