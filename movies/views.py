from django.shortcuts import render, get_object_or_404, redirect
from .models import Movie, Episode, Review
from .forms import ReviewForm      # <--- QUAN TRỌNG: Đã thêm dòng này để sửa lỗi của bạn
from django.db.models import Q  # <--- Dòng này quan trọng nhất để sửa lỗi của bạn
from .models import Genre # Nhớ import Genre nếu chưa có
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required


# 1. View Trang chủ
def home(request):
    featured_movies = Movie.objects.order_by('-vote_average')[:5]
    latest_movies = Movie.objects.order_by('-release_date')[:12]
    
    context = {
        'featured_movies': featured_movies,
        'latest_movies': latest_movies,
    }
    return render(request, 'home.html', context)

# 2. View Chi tiết phim
def movie_detail(request, slug):
    movie = get_object_or_404(Movie, slug=slug)
    related_movies = Movie.objects.filter(genres__in=movie.genres.all()).exclude(id=movie.id).distinct()[:6]
    
    # 1. Lấy danh sách review cũ
    reviews = movie.reviews.all().order_by('-created_at')
    
    # 2. Xử lý Form thêm review mới
    if request.method == 'POST':
        if request.user.is_authenticated: # Chỉ cho user đã đăng nhập
            form = ReviewForm(request.POST)
            if form.is_valid():
                new_review = form.save(commit=False)
                new_review.user = request.user
                new_review.movie = movie
                new_review.save()
                return redirect('movie_detail', slug=slug) # Load lại trang
        else:
            return redirect('account_login') # Chưa đăng nhập thì đá về trang login

    else:
        form = ReviewForm()

    context = {
        'movie': movie,
        'related_movies': related_movies,
        'reviews': reviews,
        'form': form
    }
    return render(request, 'detail.html', context)
# 3. View Xem phim
# Sửa hàm này để nhận thêm tham số episode_id (mặc định là None)
def movie_watch(request, slug, episode_id=None):
    movie = get_object_or_404(Movie, slug=slug)
    
    # Logic chọn tập phim:
    if episode_id:
        # Nếu trên URL có ID tập -> Lấy đúng tập đó
        current_episode = get_object_or_404(Episode, id=episode_id, movie=movie)
    else:
        # Nếu không có (URL gốc) -> Lấy tập đầu tiên
        current_episode = movie.episodes.first()
    
    context = {
        'movie': movie,
        'episode': current_episode,
    }
    return render(request, 'watch.html', context)

# 4. View Tìm kiếm (Có phân trang)
def search(request):
    query = request.GET.get('q')
    if query:
        movie_list = Movie.objects.filter(
            Q(title__icontains=query) | Q(overview__icontains=query)
        )
    else:
        movie_list = []
    
    # Phân trang: 18 phim/trang
    paginator = Paginator(movie_list, 18)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'movies': page_obj, # Đổi biến movies thành page_obj (đã cắt nhỏ)
        'query': query
    }
    return render(request, 'search.html', context)

# 5. View Lọc phim theo danh mục (Có phân trang)
def movie_by_category(request, category_code):
    movie_list = Movie.objects.filter(category=category_code).order_by('-release_date')
    
    # Phân trang: 18 phim/trang
    paginator = Paginator(movie_list, 18)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    category_name = "Phim Lẻ" if category_code == 'L' else "Phim Bộ"
    
    context = {
        'movies': page_obj, 
        'category_name': category_name
    }
    return render(request, 'category.html', context)

# 6. View Lọc phim theo Thể loại (Có phân trang)
def movie_by_genre(request, genre_id):
    genre = get_object_or_404(Genre, id=genre_id)
    movie_list = Movie.objects.filter(genres=genre).order_by('-release_date')
    
    # Phân trang: 18 phim/trang
    paginator = Paginator(movie_list, 18)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'movies': page_obj,
        'category_name': f"Thể loại: {genre.name}"
    }
    return render(request, 'category.html', context)

# 7. View Trang Cá nhân (Profile)
@login_required(login_url='account_login') # Bắt buộc đăng nhập mới được vào
def profile(request):
    # Lấy danh sách bình luận của chính user đó
    my_reviews = Review.objects.filter(user=request.user).order_by('-created_at')
    
    context = {
        'reviews': my_reviews
    }
    return render(request, 'profile.html', context)

# 8. Xử lý Thêm/Xóa Yêu thích
@login_required(login_url='account_login')
def toggle_favorite(request, slug):
    movie = get_object_or_404(Movie, slug=slug)
    
    if request.user in movie.favorites.all():
        # Nếu đã thích rồi -> Xóa khỏi danh sách
        movie.favorites.remove(request.user)
        # (Tùy chọn) Gửi thông báo nhỏ
        # messages.success(request, f"Đã xóa {movie.title} khỏi tủ phim.")
    else:
        # Nếu chưa thích -> Thêm vào danh sách
        movie.favorites.add(request.user)
        # messages.success(request, f"Đã thêm {movie.title} vào tủ phim.")
    
    # Load lại trang chi tiết phim
    return redirect('movie_detail', slug=slug)

# 9. Trang Tủ phim cá nhân
@login_required(login_url='account_login')
def bookmark_list(request):
    # Lấy danh sách phim mà user hiện tại đã thả tim
    movies = request.user.favorite_movies.all().order_by('-id')
    
    context = {
        'movies': movies
    }
    return render(request, 'bookmarks.html', context)

# 10. Xử lý Xóa bình luận
@login_required(login_url='account_login')
def delete_review(request, review_id):
    # Tìm bình luận theo ID, nếu không thấy thì báo lỗi 404
    review = get_object_or_404(Review, id=review_id)
    
    # KIỂM TRA QUYỀN: Chỉ xóa nếu người đang đăng nhập là chủ nhân bình luận
    if request.user == review.user:
        review.delete()
    
    # Xóa xong thì quay lại trang chi tiết phim đó
    return redirect('movie_detail', slug=review.movie.slug)