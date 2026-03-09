from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from posts import views  # Bütün funksiyaları views vasitəsilə çağıracağıq

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home_view, name='home'),
    path('all-posts/', views.all_posts_view, name='all_posts'),
    path('category/<slug:slug>/', views.category_detail, name='category_detail'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    path('search/', views.search_view, name='search'),
]

# Şəkillərin (Media) görünməsi üçün mütləq olan hissə:
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)