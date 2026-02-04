from django.urls import path
from . import views

urlpatterns = [
    # Trang chủ
    path('', views.home, name='home'),
    
    # Chi tiết phim
    path('phim/<slug:slug>/', views.movie_detail, name='movie_detail'),
    
    # Xem phim
   path('xem-phim/<slug:slug>/', views.movie_watch, name='movie_watch'),
    
    # 2. Đường dẫn xem tập cụ thể (Thêm dòng này)
    path('xem-phim/<slug:slug>/<int:episode_id>/', views.movie_watch, name='movie_watch_episode'),

    # Tìm kiếm (Mới thêm)
    path('tim-kiem/', views.search, name='search'),

    path('danh-muc/<str:category_code>/', views.movie_by_category, name='movie_category'),

    path('the-loai/<int:genre_id>/', views.movie_by_genre, name='movie_by_genre'),

    path('trang-ca-nhan/', views.profile, name='profile'),

    # Đường dẫn xử lý thả tim
    path('yeu-thich/<slug:slug>/', views.toggle_favorite, name='toggle_favorite'),
    
    # Đường dẫn xem tủ phim
    path('tu-phim/', views.bookmark_list, name='bookmark_list'),

    path('xoa-binh-luan/<int:review_id>/', views.delete_review, name='delete_review'),
]