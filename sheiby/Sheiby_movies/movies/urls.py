from django.urls import path
from . import views
urlpatterns = [
    path('', views.MovieList.as_view(), name='movies'),
    path('add_movie/',views.AddMovie.as_view(), name = 'add_movie'),
    # path('movie/<int:pk>',views.MovieDetail.as_view(),name='movie_detail'),
    path('movie/<int:pk>', views.movie_detail, name='movie_detail'),

    path('movie/<int:pk>/delete',views.MovieDelete.as_view(),name='movie_delete'),

    path('movie/<int:pk>/update',views.MovieUpdate.as_view(),name='movie_update'),
    path('review/<int:pk>/delete/', views.delete_review, name='delete_review'),

    path('review/<int:pk>/edit/', views.edit_review, name='edit_review'),

    # تغییر بده به:
    path('review/edit/<int:movie_pk>/', views.edit_review, name='edit_review'),



    ]