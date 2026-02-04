from django.contrib import admin
from .models import Genre, Movie, Episode, Review
from django.utils.html import format_html

# 1. Cấu hình bảng Thể loại
@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name', 'tmdb_id')
    search_fields = ('name',)

# 2. Cấu hình bảng Phim
@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    # Hiển thị các cột này ra danh sách
    list_display = ('title', 'display_poster', 'vote_average', 'release_date', 'tmdb_id')
    
    # Thanh tìm kiếm theo tên phim
    search_fields = ('title', 'overview')
    
    # Bộ lọc bên tay phải (lọc theo thể loại, năm phát hành)
    list_filter = ('genres', 'release_date')
    
    # Tự động tạo slug khi nhập tên (tiện lợi khi nhập tay)
    prepopulated_fields = {'slug': ('title',)}

    # Hàm hiển thị ảnh nhỏ trong trang admin
    def display_poster(self, obj):
        if obj.poster_path:
            return format_html('<img src="{}" width="50" height="75" />', obj.poster_path)
        return "No Image"
    display_poster.short_description = 'Poster'

# 3. Cấu hình bảng Tập phim
@admin.register(Episode)
class EpisodeAdmin(admin.ModelAdmin):
    list_display = ('movie', 'episode_number', 'title', 'video_url')
    search_fields = ('movie__title',) # Tìm tập theo tên phim
    list_filter = ('movie',)

# 4. Cấu hình bảng Bình luận (THÊM ĐOẠN NÀY)
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    # Hiển thị: Người dùng, Phim, Điểm, Nội dung, Thời gian
    list_display = ('user', 'movie', 'rating', 'content', 'created_at')
    
    # Cho phép tìm kiếm theo: Nội dung comment, Tên user, Tên phim
    search_fields = ('content', 'user__username', 'movie__title')
    
    # Bộ lọc bên phải: Lọc theo số sao, lọc theo ngày
    list_filter = ('rating', 'created_at')