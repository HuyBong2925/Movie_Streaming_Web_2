import requests
import os
from django.core.management.base import BaseCommand
from movies.models import Movie, Genre
from django.utils.text import slugify
from dotenv import load_dotenv

class Command(BaseCommand):
    help = 'Tải dữ liệu phim, thể loại và trailer từ TMDB'

    def handle(self, *args, **kwargs):
        load_dotenv()
        api_key = os.getenv('TMDB_API_KEY')
        
        if not api_key:
            self.stdout.write(self.style.ERROR('Lỗi: Chưa có TMDB_API_KEY trong file .env'))
            return

        base_url = "https://api.themoviedb.org/3"
        img_base = "https://image.tmdb.org/t/p/w500"
        backdrop_base = "https://image.tmdb.org/t/p/original"

        # --- PHẦN 1: TẢI THỂ LOẠI (GENRES) ---
        self.stdout.write("--- Đang tải danh sách thể loại... ---")
        genre_url = f"{base_url}/genre/movie/list?api_key={api_key}&language=vi-VN"
        resp = requests.get(genre_url)
        if resp.status_code == 200:
            genres = resp.json().get('genres', [])
            for g in genres:
                Genre.objects.get_or_create(tmdb_id=g['id'], defaults={'name': g['name']})
            self.stdout.write(self.style.SUCCESS(f"-> Đã cập nhật {len(genres)} thể loại."))

        # --- PHẦN 2: TẢI PHIM (MOVIES) ---
        self.stdout.write("--- Đang tải danh sách phim phổ biến... ---")
        
        # Bạn có thể sửa range(1, 2) thành range(1, 6) để tải 5 trang (100 phim)
        for page in range(1, 5): 
            movie_url = f"{base_url}/movie/popular?api_key={api_key}&language=vi-VN&page={page}"
            resp = requests.get(movie_url)
            
            if resp.status_code != 200:
                continue

            movies = resp.json().get('results', [])
            for item in movies:
                if Movie.objects.filter(tmdb_id=item['id']).exists():
                    continue # Bỏ qua nếu phim đã có

                # --- LOGIC LẤY TRAILER (VIDEO) ---
                # Gọi thêm API để lấy key Youtube
                video_url = f"{base_url}/movie/{item['id']}/videos?api_key={api_key}"
                video_resp = requests.get(video_url)
                trailer_key = None
                
                if video_resp.status_code == 200:
                    videos = video_resp.json().get('results', [])
                    for vid in videos:
                        # Ưu tiên lấy Trailer trên Youtube
                        if vid['site'] == 'YouTube' and vid['type'] == 'Trailer':
                            trailer_key = vid['key']
                            break
                
                # --- LƯU VÀO DATABASE ---
                movie = Movie(
                    title=item['title'],
                    overview=item['overview'],
                    poster_path=f"{img_base}{item['poster_path']}" if item['poster_path'] else None,
                    backdrop_path=f"{backdrop_base}{item['backdrop_path']}" if item['backdrop_path'] else None,
                    vote_average=item['vote_average'],
                    release_date=item['release_date'] if item['release_date'] else None,
                    tmdb_id=item['id'],
                    trailer_key=trailer_key # Lưu key Youtube vào đây
                )
                movie.save()

                # Gán thể loại
                for g_id in item['genre_ids']:
                    try:
                        g_obj = Genre.objects.get(tmdb_id=g_id)
                        movie.genres.add(g_obj)
                    except Genre.DoesNotExist:
                        pass
                
                self.stdout.write(f"Đã thêm: {item['title']}")

        self.stdout.write(self.style.SUCCESS("--- HOÀN TẤT QUÁ TRÌNH CÀO DỮ LIỆU ---"))