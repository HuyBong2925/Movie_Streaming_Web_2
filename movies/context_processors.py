from .models import Genre

def global_genres(request):
    # Lấy tất cả thể loại từ Database để dùng cho Menu ở mọi trang
    return {
        'global_genres': Genre.objects.all().order_by('name')
    }