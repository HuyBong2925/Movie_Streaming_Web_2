from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

# 1. Bảng Thể loại
class Genre(models.Model):
    name = models.CharField(max_length=100)
    tmdb_id = models.IntegerField(unique=True, null=True, blank=True)

    def __str__(self):
        return self.name

# 2. Bảng Phim (Đã tối ưu)
class Movie(models.Model):

    CATEGORY_CHOICES = [
        ('L', 'Phim Lẻ'),
        ('B', 'Phim Bộ'),
    ]
    category = models.CharField(max_length=1, choices=CATEGORY_CHOICES, default='L', verbose_name="Phân loại")

    favorites = models.ManyToManyField(User, related_name='favorite_movies', blank=True)
    
    title = models.CharField(max_length=255)
    # Thêm slug để URL đẹp hơn (ví dụ: ten-phim-la-gi)
    slug = models.SlugField(max_length=255, unique=True, blank=True) 
    overview = models.TextField(blank=True, null=True)
    
    poster_path = models.CharField(max_length=255, blank=True, null=True)
    backdrop_path = models.CharField(max_length=255, blank=True, null=True)
    
    # Thêm trường lưu mã Trailer YouTube
    trailer_key = models.CharField(max_length=100, blank=True, null=True) 
    
    vote_average = models.FloatField(default=0.0)
    tmdb_id = models.IntegerField(unique=True)
    
    genres = models.ManyToManyField(Genre, related_name='movies')
    release_date = models.DateField(null=True, blank=True)
    
    # Hàm tự động tạo slug từ tên phim khi lưu
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

# 3. Bảng Tập phim
class Episode(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='episodes')
    episode_number = models.IntegerField()
    title = models.CharField(max_length=255, blank=True)
    video_url = models.URLField(max_length=500)
    
    def __str__(self):
        return f"{self.movie.title} - Tập {self.episode_number}"
    
# Thêm Class Review mới
class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE) # Ai bình luận?
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='reviews') # Bình luận phim nào?
    content = models.TextField(verbose_name="Nội dung")
    rating = models.IntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        verbose_name="Điểm (1-10)"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.movie.title}"