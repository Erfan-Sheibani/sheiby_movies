from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import UserPassesTestMixin
from django.db.models import Q, Avg
from django.http import HttpResponseForbidden
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import DetailView, DeleteView, ListView
from django.views.generic.edit import CreateView, UpdateView
from .forms import MovieForm , ReviewForm
from movies.models import Movie,Review
from django.contrib import messages


from django.contrib.auth.mixins import UserPassesTestMixin
class MovieList(ListView):
    model = Movie
    template_name = 'movies/movies.html'
    context_object_name = 'movies'
    paginate_by = 5
    def get_queryset(self):
        query = self.request.GET.get('q')
        if query:
            return Movie.objects.filter(Q(name__icontains=query)|
                                        Q(director__fullname__icontains=query)|
                                        Q(stars__icontains=query) |
                                        Q(genre__name__icontains=query) |
                                        Q(created_at__icontains=query)).distinct()
        return Movie.objects.all()

class StaffRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and \
               self.request.user.user_type in ['STAFF', 'SUPERUSER']

class AddMovie(StaffRequiredMixin, CreateView):
    model = Movie
    form_class = MovieForm
    template_name = 'movies/add_movie.html'
    success_url = reverse_lazy('movies')
    # gereftane user bara save
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    reviews = movie.reviews.all()

    #MIANGIIN
    avg_rating = movie.reviews.aggregate(Avg('rating'))['rating__avg']
    average_rating = round(avg_rating, 1) if avg_rating else 0

    user_review = None
    if request.user.is_authenticated:
        user_review = movie.reviews.filter(user=request.user).first()

    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.error(request, 'You must be logged in to review.')
            return redirect('login')

        cm_form = ReviewForm(request.POST, instance=user_review)

        if cm_form.is_valid():
            review = cm_form.save(commit=False)
            review.movie = movie
            review.user = request.user
            review.save()

            if user_review:
                messages.success(request, 'Your review has been updated!')
            else:
                messages.success(request, 'Your review has been submitted!')

            return redirect('movie_detail', pk=pk)
        else:

            messages.error(request, 'Please fix the errors below.')
    else:
        cm_form = ReviewForm(instance=user_review)

    context = {
        'movie': movie,
        'average_rating': average_rating,
        'reviews': reviews,
        'review_form': cm_form,
        'user_review': user_review,
    }

    return render(request, 'movies/detail_movies.html', context)
class MovieDelete(StaffRequiredMixin,DeleteView):
    model = Movie
    template_name = 'movies/movie_delete.html'
    success_url = reverse_lazy('movies')

class MovieUpdate(StaffRequiredMixin,UpdateView):
    model = Movie
    form_class = MovieForm
    template_name = 'movies/add_movie.html'
    success_url = reverse_lazy('movies')
    context_object_name = 'movie'


@login_required
def delete_review(request, pk):
    # اول review رو پیدا کن (بدون فیلتر user)
    review = get_object_or_404(Review, pk=pk)

    # چک کن که آیا کاربر مجاز به حذف هست یا نه
    if review.user != request.user and not request.user.is_staff and not request.user.is_superuser:
        # اگه نه صاحب review، نه staff، نه admin باشه -> ممنوع
        return HttpResponseForbidden("You don't have permission to delete this review")

    # اگه مجاز بود، حذف کن
    if request.method == 'POST':
        movie_pk = review.movie.pk
        review.delete()
        return redirect('movie_detail', pk=movie_pk)

    # اگه GET بود، به صفحه movie برگردون
    return redirect('movie_detail', pk=review.movie.pk)


@login_required
def edit_review(request, movie_pk):
    movie = get_object_or_404(Movie, pk=movie_pk)

    # سعی کن review کاربر رو پیدا کنی (اگه داشت)
    try:
        review = Review.objects.get(movie=movie, user=request.user)
        is_edit = True  # در حال ویرایش
    except Review.DoesNotExist:
        review = None
        is_edit = False  # در حال افزودن

    if request.method == 'POST':
        rating = request.POST.get('rating')
        text = request.POST.get('text')

        if is_edit:
            # بروزرسانی review موجود
            review.rating = rating
            review.text = text
            review.save()
        else:
            # ساخت review جدید
            Review.objects.create(
                movie=movie,
                user=request.user,
                rating=rating,
                text=text
            )

        return redirect('movie_detail', pk=movie_pk)

    context = {
        'movie': movie,
        'review': review,
        'is_edit': is_edit,
    }
    return render(request, 'edit_review.html', context)



